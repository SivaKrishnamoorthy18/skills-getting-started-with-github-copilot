from fastapi.testclient import TestClient

from src import app as app_module


def test_unregister_participant_from_activity():
    client = TestClient(app_module.app)
    activity_name = "Chess Club"
    email = "michael@mergington.edu"
    original_participants = list(app_module.activities[activity_name]["participants"])

    try:
        response = client.delete(f"/activities/{activity_name}/signup/{email}")

        assert response.status_code == 200
        assert email not in app_module.activities[activity_name]["participants"]
        assert response.json()["message"] == f"Unregistered {email} from {activity_name}"
    finally:
        app_module.activities[activity_name]["participants"] = original_participants
