# Hospital API - Render Deployment

A simple Flask API for managing hospital appointments.

## Local Setup

1. Install dependencies:
```bash
pip install -r requirements.txt
```

2. Run the application:
```bash
python app.py
```

## API Endpoints

### Health Check
- GET `/health`
  - Returns: `{"status": "ok"}`

### Appointments

#### Create Appointment
- POST `/appointments`
- Request body example:
```json
{
  "name": "John",
  "date": "2025-08-30"
}
```

#### Get Appointments
- GET `/appointments`
- Returns list of all appointments

## Deployment

1. Code pushed to GitHub
2. Connected GitHub to Render
3. Configured Build & Start Commands:
   - Build Command: `pip install -r requirements.txt`
   - Start Command: `gunicorn app:app`
4. Deployed and tested

## Public URL
[URL will be added after deployment]