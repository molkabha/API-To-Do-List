import logging
import pytest
from fastapi.testclient import TestClient
from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker
from main import app, get_db
from database import Base

logger = logging.getLogger(__name__)

SQLALCHEMY_DATABASE_URL = "sqlite:///./test.db"

engine = create_engine(SQLALCHEMY_DATABASE_URL, connect_args={"check_same_thread": False})
TestingSessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base.metadata.create_all(bind=engine)

def override_get_db():
    try:
        db = TestingSessionLocal()
        yield db
    finally:
        db.close()

app.dependency_overrides[get_db] = override_get_db

@pytest.fixture(scope="session")
def client():
    return TestClient(app)

@pytest.fixture(autouse=True)
def clean_db():
    Base.metadata.drop_all(bind=engine)
    Base.metadata.create_all(bind=engine)
    yield
    Base.metadata.drop_all(bind=engine)

def test_create_task(client, record_property):
    logger.info("Création d'une tâche avec titre 'Test Task'")
    response = client.post(
        "/tasks",
        json={"title": "Test Task", "description": "Test Description"}
    )
    logger.info(f"Réponse création tâche: {response.json()}")
    record_property("create_task_response", response.json())
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["description"] == "Test Description"
    assert data["completed"] is False
    assert "id" in data
    assert "created_at" in data

def test_get_tasks(client, record_property):
    logger.info("Création de deux tâches pour test récupération")
    client.post("/tasks", json={"title": "Task 1"})
    client.post("/tasks", json={"title": "Task 2"})
    
    response = client.get("/tasks")
    logger.info(f"Réponse liste tâches: {response.json()}")
    record_property("get_tasks_response", response.json())
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["title"] == "Task 1"
    assert data[1]["title"] == "Task 2"

def test_get_task_by_id(client, record_property):
    logger.info("Création d'une tâche pour test récupération par ID")
    create_response = client.post("/tasks", json={"title": "Test Task"})
    task_id = create_response.json()["id"]
    
    response = client.get(f"/tasks/{task_id}")
    logger.info(f"Réponse récupération tâche par id {task_id}: {response.json()}")
    record_property("get_task_by_id_response", response.json())
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Test Task"
    assert data["id"] == task_id

def test_get_task_not_found(client, record_property):
    logger.info("Test récupération tâche inexistante (id=999)")
    response = client.get("/tasks/999")
    logger.info(f"Réponse tâche non trouvée: {response.json()}")
    record_property("get_task_not_found_response", response.json())
    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

def test_update_task(client, record_property):
    logger.info("Création d'une tâche pour test mise à jour")
    create_response = client.post("/tasks", json={"title": "Original Title"})
    task_id = create_response.json()["id"]
    
    logger.info(f"Mise à jour tâche id {task_id}")
    response = client.put(
        f"/tasks/{task_id}",
        json={"title": "Updated Title", "completed": True}
    )
    logger.info(f"Réponse mise à jour tâche: {response.json()}")
    record_property("update_task_response", response.json())
    assert response.status_code == 200
    data = response.json()
    assert data["title"] == "Updated Title"
    assert data["completed"] is True

def test_update_task_not_found(client, record_property):
    logger.info("Test mise à jour tâche inexistante (id=999)")
    response = client.put(
        "/tasks/999",
        json={"title": "Updated Title"}
    )
    logger.info(f"Réponse mise à jour tâche non trouvée: {response.json()}")
    record_property("update_task_not_found_response", response.json())
    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"

def test_delete_task(client, record_property):
    logger.info("Création d'une tâche pour test suppression")
    create_response = client.post("/tasks", json={"title": "Test Task"})
    task_id = create_response.json()["id"]
    
    logger.info(f"Suppression tâche id {task_id}")
    response = client.delete(f"/tasks/{task_id}")
    logger.info(f"Réponse suppression tâche: {response.json()}")
    record_property("delete_task_response", response.json())
    assert response.status_code == 200
    assert response.json()["message"] == "Task deleted successfully"
    
    logger.info(f"Vérification que tâche id {task_id} n'existe plus")
    get_response = client.get(f"/tasks/{task_id}")
    logger.info(f"Réponse récupération après suppression: {get_response.json()}")
    record_property("get_after_delete_response", get_response.json())
    assert get_response.status_code == 404

def test_delete_task_not_found(client, record_property):
    logger.info("Test suppression tâche inexistante (id=999)")
    response = client.delete("/tasks/999")
    logger.info(f"Réponse suppression tâche non trouvée: {response.json()}")
    record_property("delete_task_not_found_response", response.json())
    assert response.status_code == 404
    assert response.json()["detail"] == "Task not found"
