"""SIGAP BERSAMA: ringkasan wilayah publik dan Survey Rasa Aman."""

from __future__ import annotations

import os
import uuid
from collections.abc import Iterator
from types import SimpleNamespace

import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine, select
from sqlalchemy.orm import Session, sessionmaker

from prediksi_presisi_api.api.deps import get_db
from prediksi_presisi_api.api.routers import messaging
from prediksi_presisi_api.api.routers import reviews as reviews_router
from prediksi_presisi_api.main import app
from prediksi_presisi_api.models import AreaReview, AuditLog, Location, Role, User
from prediksi_presisi_api.security.passwords import hash_password

DATABASE_URL = os.environ.get("DATABASE_URL", "")
PASSWORD = "KataSandiUji#2026"  # noqa: S105
KEY = "kunci-uji-bot"
BOT = {"X-Messaging-Key": KEY}
pytestmark = pytest.mark.skipif(not DATABASE_URL, reason="DATABASE_URL tidak diisi")


@pytest.fixture
def session() -> Iterator[Session]:
    engine = create_engine(DATABASE_URL, future=True)
    connection = engine.connect()
    transaction = connection.begin()
    opened = sessionmaker(bind=connection, expire_on_commit=False)()
    yield opened
    opened.close()
    transaction.rollback()
    connection.close()
    engine.dispose()


@pytest.fixture
def client(session: Session, monkeypatch: pytest.MonkeyPatch) -> Iterator[TestClient]:
    monkeypatch.setattr(messaging, "get_settings", lambda: SimpleNamespace(messaging_api_key=KEY))
    app.dependency_overrides[get_db] = lambda: session
    reviews_router.limiter.reset()
    with TestClient(app) as test_client:
        yield test_client
    app.dependency_overrides.clear()
    reviews_router.limiter.reset()


def _kelurahan(session: Session) -> Location:
    row = session.scalar(
        select(Location).where(Location.kelurahan.is_not(None)).order_by(Location.grid_id)
    )
    assert row is not None
    return row


def _login(client: TestClient, session: Session, role_name: str) -> dict[str, str]:
    role = session.scalar(select(Role).where(Role.role_name == role_name))
    assert role is not None
    user = User(
        code=f"USER-UJI-{uuid.uuid4().hex[:6]}",
        username=f"uji.{uuid.uuid4().hex[:6]}",
        password_hash=hash_password(PASSWORD),
        role_id=role.role_id,
        status="ACTIVE",
        must_change_password=False,
    )
    session.add(user)
    session.flush()
    token = client.post(
        "/api/v1/auth/login", json={"username": user.username, "password": PASSWORD}
    ).json()["access_token"]
    return {"Authorization": f"Bearer {token}"}


# --- ringkasan wilayah -------------------------------------------------------------------


def test_public_summary_waits_for_humas_and_then_is_simple_and_free_of_predictions(
    client: TestClient, session: Session
) -> None:
    """Naskah Taskap revisi, Lampiran K huruf I: ringkasan wilayah tayang setelah disetujui
    Humas. Sebelum itu yang keluar hanya daftar wilayah — tanpa angka dan tanpa tingkat."""
    withheld = client.get("/api/v1/public/areas/summary")
    assert withheld.status_code == 200
    held = withheld.json()
    assert held["published"] is False and held["notice"]
    assert held["areas"] == [] and held["kecamatan"] == []
    assert held["directory"], "daftar wilayah harus tetap ada"
    assert set(held["directory"][0]) == {
        "kelurahan", "kecamatan", "polsek", "rating", "rating_count",
    }  # fmt: skip
    for leaked in ('"total"', '"by_threat"', '"by_month"', '"level"'):
        assert leaked not in withheld.text, leaked

    # Bot (/wilayah) membaca ringkasan yang sama: sebelum disetujui, tanpa angka dan tingkat.
    name = held["directory"][0]["kelurahan"]
    assert (
        client.get("/api/v1/messaging/area-status", params={"kelurahan": name}).status_code == 401
    ), "tanpa kunci bot harus ditolak"
    waiting = client.get("/api/v1/messaging/area-status", params={"kelurahan": name}, headers=BOT)
    assert waiting.status_code == 200, waiting.text
    assert waiting.json()["published"] is False and "Humas" in waiting.json()["text"]
    for leaked in ('"total"', '"by_threat"', '"level"', "TINGGI", "SEDANG", "RENDAH"):
        assert leaked not in waiting.text, leaked

    # Hanya pemegang `public_info:approve` (Humas, Administrator) yang menyetujui.
    for role in ("Pimpinan", "Kasat Intelkam"):
        refused = client.post(
            "/api/v1/area-summary/approval", json={}, headers=_login(client, session, role)
        )
        assert refused.status_code == 403, role
    humas = _login(client, session, "Humas")
    state = client.get("/api/v1/area-summary/approval", headers=humas).json()
    assert state["approved"] is False and state["period"] == held["period"]
    approved = client.post(
        "/api/v1/area-summary/approval", json={"note": "diperiksa"}, headers=humas
    )
    assert approved.status_code == 201, approved.text
    assert approved.json()["approved"] is True
    again = client.post("/api/v1/area-summary/approval", json={}, headers=humas)
    assert again.status_code == 409
    entry = session.scalar(select(AuditLog).where(AuditLog.action == "APPROVE_AREA_SUMMARY"))
    assert entry is not None and entry.resource_id == held["period"]

    response = client.get("/api/v1/public/areas/summary")
    assert response.status_code == 200
    body = response.json()
    assert body["published"] is True and body["approved_at"] and body["notice"] is None
    assert body["status"] == "PROPOSED" and "tertil" in body["basis"]
    assert len(body["months"]) == 12
    assert body["areas"], "master kelurahan kosong"
    area = body["areas"][0]
    assert set(area) == {
        "kelurahan", "kecamatan", "polsek", "total", "level", "by_threat", "by_month",
        "rating", "rating_count",
    }  # fmt: skip
    assert area["level"] in {"RENDAH", "SEDANG", "TINGGI"}
    assert len(area["by_month"]) == 12
    # Tidak ada skor, prediksi, koordinat, maupun kode kejadian pada respons publik.
    text = response.text
    for forbidden in ("risk_score", "confidence", "prediction", "latitude", "KJD-"):
        assert forbidden not in text, forbidden
    levels = {row["level"] for row in body["areas"]}
    assert levels <= {"RENDAH", "SEDANG", "TINGGI"}

    # Setelah disetujui, /wilayah menjawab hal yang sama dengan kartu kelurahan di peta.
    shown = client.get(
        "/api/v1/messaging/area-status",
        params={"kelurahan": area["kelurahan"].upper()},
        headers=BOT,
    )
    assert shown.status_code == 200, shown.text
    status_body = shown.json()
    assert status_body["published"] is True and status_body["kelurahan"] == area["kelurahan"]
    assert status_body["level"] == area["level"] and status_body["total"] == area["total"]
    message = status_body["text"]
    assert "STATUS WILAYAH" in message and f"*{area['level']}*" in message
    assert "PROPOSED" in message and "bukan prediksi" in message
    for forbidden in ("risk_score", "confidence", "latitude", "KJD-", "SAMAPTA", "RESKRIM"):
        assert forbidden not in shown.text, forbidden
    unknown = client.get(
        "/api/v1/messaging/area-status", params={"kelurahan": "Nirwana"}, headers=BOT
    )
    assert unknown.status_code == 404
    assert body["kecamatan"] and body["kecamatan"][0]["level"] in levels | {
        "RENDAH",
        "SEDANG",
        "TINGGI",
    }


# --- survey rasa aman --------------------------------------------------------------------


def test_a_review_is_anonymous_pending_and_rate_limited(
    client: TestClient, session: Session
) -> None:
    area = _kelurahan(session)
    body = {
        "kecamatan": area.kecamatan,
        "kelurahan": area.kelurahan,
        "rating": 4,
        "comment": "Cukup aman, lampu jalan terang.",
    }
    response = client.post("/api/v1/public/reviews", json=body)
    assert response.status_code == 201, response.text
    code = response.json()["code"]
    assert code.startswith("ULS-") and response.json()["status"] == "PENDING"

    review = session.scalar(select(AreaReview).where(AreaReview.code == code))
    assert review is not None and review.status == "PENDING"
    assert not any(c.name in ("name", "phone", "chat_id") for c in AreaReview.__table__.columns)

    # Identitas ditolak, nilai di luar 1-5 ditolak, kelurahan asing ditolak.
    assert client.post("/api/v1/public/reviews", json={**body, "nama": "Budi"}).status_code == 400
    assert client.post("/api/v1/public/reviews", json={**body, "rating": 9}).status_code == 400
    assert (
        client.post("/api/v1/public/reviews", json={**body, "kelurahan": "Antah"}).status_code
        == 400
    )

    # Belum tayang: tidak muncul di kanal publik, dan rata-rata belum ada.
    shown = client.get("/api/v1/public/reviews", params={"kelurahan": area.kelurahan}).json()
    assert code not in [row["code"] for row in shown["data"]]

    # Kuota 3/jam per alamat.
    client.post("/api/v1/public/reviews", json=body)
    client.post("/api/v1/public/reviews", json=body)
    assert client.post("/api/v1/public/reviews", json=body).status_code == 429

    entry = session.scalar(select(AuditLog).where(AuditLog.resource_id == code))
    assert entry is not None and entry.action == "SUBMIT_AREA_REVIEW" and entry.user_id is None


def test_moderation_publishes_and_only_published_count(
    client: TestClient, session: Session
) -> None:
    area = _kelurahan(session)
    body = {
        "kecamatan": area.kecamatan,
        "kelurahan": area.kelurahan,
        "rating": 5,
        "comment": "Patroli sering lewat.",
    }
    code = client.post("/api/v1/public/reviews", json=body).json()["code"]

    assert client.get("/api/v1/reviews").status_code == 401
    assert (
        client.get("/api/v1/reviews", headers=_login(client, session, "Polsek")).status_code == 403
    )

    admin = _login(client, session, "Administrator")
    queue = client.get("/api/v1/reviews?status=PENDING", headers=admin).json()
    assert code in [row["code"] for row in queue["data"]]

    published = client.post(
        f"/api/v1/reviews/{code}/moderate", json={"decision": "PUBLISH"}, headers=admin
    )
    assert published.status_code == 200 and published.json()["status"] == "PUBLISHED"
    assert (
        client.post(
            f"/api/v1/reviews/{code}/moderate", json={"decision": "PUBLISH"}, headers=admin
        ).status_code
        == 409
    )

    shown = client.get("/api/v1/public/reviews", params={"kelurahan": area.kelurahan}).json()
    assert code in [row["code"] for row in shown["data"]]
    assert shown["average"] is not None and shown["count"] >= 1
    # Nilai rata-rata juga tampil pada daftar wilayah — tidak bergantung pada persetujuan
    # ringkasan kejadian (survei adalah persepsi warga, bukan angka kejadian).
    summary = client.get("/api/v1/public/areas/summary").json()
    mine = next(row for row in summary["directory"] if row["kelurahan"] == area.kelurahan)
    assert mine["rating_count"] >= 1

    entry = session.scalar(
        select(AuditLog).where(
            AuditLog.action == "MODERATE_AREA_REVIEW", AuditLog.resource_id == code
        )
    )
    assert entry is not None and entry.detail is not None
    assert entry.detail["to"] == "PUBLISHED"


def test_moderation_queue_appears_in_the_administrator_notifications(
    client: TestClient, session: Session
) -> None:
    area = _kelurahan(session)
    client.post(
        "/api/v1/public/reviews",
        json={"kecamatan": area.kecamatan, "kelurahan": area.kelurahan, "rating": 2},
    )
    feed = client.get(
        "/api/v1/notifications", headers=_login(client, session, "Administrator")
    ).json()
    group = next(g for g in feed["groups"] if g["kind"] == "REVIEW")
    assert group["total"] >= 1 and group["href"] == "/ops/survey"


def test_quarterly_survey_reports_respondents_and_coverage(
    client: TestClient, session: Session
) -> None:
    """Naskah 4.7 h: hasil survei per triwulan disertai cakupan responden."""
    area = _kelurahan(session)
    before = client.get("/api/v1/public/survey/quarterly").json()
    assert len(before["quarters"]) == 4 and before["quarters"][0]["running"] is True
    assert before["quarters"][0]["label"].startswith("Triwulan ")
    starting = before["quarters"][0]["respondents"]

    body = {"kecamatan": area.kecamatan, "kelurahan": area.kelurahan, "rating": 4}
    code = client.post("/api/v1/public/reviews", json=body).json()["code"]
    # Yang belum tayang belum menjadi responden.
    assert (
        client.get("/api/v1/public/survey/quarterly").json()["quarters"][0]["respondents"]
        == starting
    )
    admin = _login(client, session, "Administrator")
    client.post(f"/api/v1/reviews/{code}/moderate", json={"decision": "PUBLISH"}, headers=admin)

    current = client.get("/api/v1/public/survey/quarterly").json()["quarters"][0]
    assert current["respondents"] == starting + 1
    assert 1 <= current["kelurahan_covered"] <= current["kelurahan_total"]
    assert current["coverage_pct"] == round(
        current["kelurahan_covered"] / current["kelurahan_total"] * 100, 1
    )
    assert "kecamatan" not in current  # rincian hanya untuk moderator

    assert client.get("/api/v1/reviews/quarterly").status_code == 401
    assert (
        client.get(
            "/api/v1/reviews/quarterly", headers=_login(client, session, "Polsek")
        ).status_code
        == 403
    )
    detail = client.get("/api/v1/reviews/quarterly", headers=admin).json()["quarters"][0]
    assert detail["submitted"] >= detail["respondents"]
    assert area.kecamatan in [row["kecamatan"] for row in detail["kecamatan"]]


def test_security_guides_are_public_and_carry_only_aggregates(client: TestClient) -> None:
    """Naskah 4.7 f: panduan kos, parkir, gedung, RT/RW — dengan pola agregat dari data."""
    response = client.get("/api/v1/public/guides")
    assert response.status_code == 200, response.text
    body = response.json()
    assert [guide["id"] for guide in body["data"]] == ["kos", "parkir", "gedung", "rtrw"]
    assert body["status"] == "PROPOSED"
    for guide in body["data"]:
        assert len(guide["steps"]) >= 4 and guide["title"] in guide["text"]
        pattern = guide["pattern"]
        assert set(pattern) == {
            "incidents",
            "share_pct",
            "top_modus",
            "peak_block",
            "peak_block_count",
            "with_time",
            "from",
            "to",
        }
        assert pattern["with_time"] <= pattern["incidents"]
    # Hanya agregat: tidak ada kelurahan, alamat, kode kejadian, maupun skor.
    text = response.text.lower()
    assert "risk_score" not in text and "inc-" not in text and "latitude" not in text
