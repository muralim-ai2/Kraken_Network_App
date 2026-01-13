# Kraken API Examples

Complete guide with curl examples for all API endpoints.

## 🔐 Authentication

### Register New User

```bash
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "newuser@example.com",
    "password": "securepassword123",
    "name": "New User"
  }'
```

**Response:**
```json
{
  "id": 5,
  "email": "newuser@example.com",
  "name": "New User",
  "created_at": "2025-11-22T18:00:00Z"
}
```

### Login

```bash
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "alice@test.com",
    "password": "password"
  }'
```

**Response:**
```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer",
  "user": {
    "id": 1,
    "email": "alice@test.com",
    "name": "Alice"
  }
}
```

**Save the token for subsequent requests:**
```bash
export TOKEN="eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9..."
```

### Get Current User

```bash
curl -X GET http://localhost:8000/api/auth/me \
  -H "Authorization: Bearer $TOKEN"
```

**Response:**
```json
{
  "id": 1,
  "email": "alice@test.com",
  "name": "Alice",
  "created_at": "2025-11-20T10:00:00Z",
  "last_active": "2025-11-22T18:00:00Z"
}
```

---

## 📡 Signals

### Create Signal

```bash
curl -X POST http://localhost:8000/api/signals \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "signal_text": "Exploring machine learning applications in healthcare diagnostics"
  }'
```

**Response:**
```json
{
  "id": 42,
  "user_id": 1,
  "signal_text": "Exploring machine learning applications in healthcare diagnostics",
  "momentum_phase": "exploring",
  "domain": "machine learning, healthcare, diagnostics",
  "created_at": "2025-11-22T18:00:00Z",
  "expires_at": null,
  "is_active": true
}
```

### Create Signal with Expiration

```bash
curl -X POST http://localhost:8000/api/signals \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "signal_text": "Stuck on implementing a recommendation algorithm",
    "expires_at": "2025-12-22T18:00:00Z"
  }'
```

### Get Personalized Signal Surface

**Session 1 (Cold Start):**
```bash
curl -X GET "http://localhost:8000/api/signals/surface?session_number=1" \
  -H "Authorization: Bearer $TOKEN"
```

**Session 3 (Trajectory Lock):**
```bash
curl -X GET "http://localhost:8000/api/signals/surface?session_number=3" \
  -H "Authorization: Bearer $TOKEN"
```

**Response:**
```json
{
  "signals": [
    {
      "id": 15,
      "author_id": 2,
      "author_name": "Bob",
      "signal_text": "Building a neural network for image classification",
      "momentum_phase": "launching",
      "domain": "machine learning, neural networks",
      "alignment": 87,
      "match_type": "trajectory",
      "created_at": "2025-11-22T17:00:00Z",
      "contribution_count": 3
    },
    {
      "id": 23,
      "author_id": 3,
      "author_name": "Charlie",
      "signal_text": "Researching ethical AI frameworks",
      "momentum_phase": "exploring",
      "domain": "ai ethics, frameworks",
      "alignment": 72,
      "match_type": "behavioral",
      "created_at": "2025-11-22T16:30:00Z",
      "contribution_count": 1
    },
    {
      "id": 8,
      "author_id": 4,
      "author_name": "David",
      "signal_text": "Looking for collaborators on a climate tech project",
      "momentum_phase": "launching",
      "domain": "climate tech, collaboration",
      "alignment": 45,
      "match_type": "random",
      "created_at": "2025-11-22T15:00:00Z",
      "contribution_count": 0
    }
  ],
  "total_count": 10,
  "distribution": {
    "high_alignment": 6,
    "adjacent": 3,
    "serendipity": 1
  }
}
```

### Get Signal Details

```bash
curl -X GET http://localhost:8000/api/signals/42 \
  -H "Authorization: Bearer $TOKEN"
```

**Response:**
```json
{
  "id": 42,
  "author_id": 2,
  "author_name": "Bob",
  "signal_text": "Building a neural network for image classification",
  "momentum_phase": "launching",
  "domain": "machine learning, neural networks",
  "created_at": "2025-11-22T17:00:00Z",
  "is_active": true,
  "contributions": [
    {
      "id": 10,
      "contributor_id": 1,
      "contributor_name": "Alice",
      "contribution_text": "I've worked with CNNs before. Happy to share my experience!",
      "created_at": "2025-11-22T17:30:00Z"
    },
    {
      "id": 11,
      "contributor_id": 3,
      "contributor_name": "Charlie",
      "contribution_text": "Check out the ResNet architecture - it's great for image tasks.",
      "created_at": "2025-11-22T17:45:00Z"
    }
  ]
}
```

### Update Signal

```bash
curl -X PUT http://localhost:8000/api/signals/42 \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "signal_text": "Launching a neural network for medical image classification",
    "is_active": true
  }'
```

### Deactivate Signal

```bash
curl -X DELETE http://localhost:8000/api/signals/42 \
  -H "Authorization: Bearer $TOKEN"
```

---

## 🎯 Interactions

### Record View Interaction

```bash
curl -X POST http://localhost:8000/api/interactions \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "signal_id": 15,
    "interaction_type": "view",
    "dwell_time_seconds": 45
  }'
```

**Response:**
```json
{
  "id": 100,
  "user_id": 1,
  "signal_id": 15,
  "interaction_type": "view",
  "dwell_time_seconds": 45,
  "created_at": "2025-11-22T18:00:00Z"
}
```

### Record Dwell Interaction

```bash
curl -X POST http://localhost:8000/api/interactions \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "signal_id": 15,
    "interaction_type": "dwell",
    "dwell_time_seconds": 120
  }'
```

### Get User Interactions

```bash
curl -X GET http://localhost:8000/api/interactions \
  -H "Authorization: Bearer $TOKEN"
```

**Response:**
```json
{
  "interactions": [
    {
      "id": 100,
      "signal_id": 15,
      "signal_text": "Building a neural network...",
      "author_name": "Bob",
      "interaction_type": "view",
      "dwell_time_seconds": 45,
      "created_at": "2025-11-22T18:00:00Z"
    },
    {
      "id": 101,
      "signal_id": 23,
      "signal_text": "Researching ethical AI...",
      "author_name": "Charlie",
      "interaction_type": "contribute",
      "contribution_text": "Great topic! I'd love to discuss...",
      "created_at": "2025-11-22T18:05:00Z"
    }
  ],
  "total_count": 2
}
```

---

## 💬 Contributions

### Submit Contribution

```bash
curl -X POST http://localhost:8000/api/contributions \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "signal_id": 15,
    "contribution_text": "I have experience with CNNs and would love to collaborate on this!"
  }'
```

**Response:**
```json
{
  "id": 25,
  "signal_id": 15,
  "contributor_id": 1,
  "contributor_name": "Alice",
  "contribution_text": "I have experience with CNNs and would love to collaborate on this!",
  "created_at": "2025-11-22T18:10:00Z"
}
```

### Get Contributions for Signal

```bash
curl -X GET http://localhost:8000/api/contributions/15 \
  -H "Authorization: Bearer $TOKEN"
```

**Response:**
```json
{
  "signal_id": 15,
  "contributions": [
    {
      "id": 25,
      "contributor_id": 1,
      "contributor_name": "Alice",
      "contribution_text": "I have experience with CNNs...",
      "created_at": "2025-11-22T18:10:00Z"
    },
    {
      "id": 26,
      "contributor_id": 3,
      "contributor_name": "Charlie",
      "contribution_text": "Check out transfer learning...",
      "created_at": "2025-11-22T18:15:00Z"
    }
  ],
  "total_count": 2
}
```

### Get User's Contributions

```bash
curl -X GET http://localhost:8000/api/contributions/user/me \
  -H "Authorization: Bearer $TOKEN"
```

**Response:**
```json
{
  "contributions": [
    {
      "id": 25,
      "signal_id": 15,
      "signal_text": "Building a neural network...",
      "signal_author_name": "Bob",
      "contribution_text": "I have experience with CNNs...",
      "created_at": "2025-11-22T18:10:00Z",
      "responses_count": 2
    }
  ],
  "total_count": 1
}
```

---

## 📊 Analytics

### Get Session History

```bash
curl -X GET http://localhost:8000/api/analytics/sessions \
  -H "Authorization: Bearer $TOKEN"
```

**Response:**
```json
{
  "sessions": [
    {
      "session_number": 1,
      "started_at": "2025-11-20T10:00:00Z",
      "ended_at": "2025-11-20T10:45:00Z",
      "signals_viewed": 12,
      "contributions_made": 3,
      "responses_received": 0,
      "trajectory_clarity": 32
    },
    {
      "session_number": 2,
      "started_at": "2025-11-21T14:00:00Z",
      "ended_at": "2025-11-21T14:30:00Z",
      "signals_viewed": 15,
      "contributions_made": 5,
      "responses_received": 2,
      "trajectory_clarity": 71
    },
    {
      "session_number": 3,
      "started_at": "2025-11-22T18:00:00Z",
      "ended_at": null,
      "signals_viewed": 8,
      "contributions_made": 2,
      "responses_received": 4,
      "trajectory_clarity": 94
    }
  ],
  "total_sessions": 3
}
```

### Get Engagement Metrics

```bash
curl -X GET http://localhost:8000/api/analytics/engagement \
  -H "Authorization: Bearer $TOKEN"
```

**Response:**
```json
{
  "total_sessions": 3,
  "total_contributions": 10,
  "total_responses": 6,
  "response_rate": 0.6,
  "trajectory_clarity": 94,
  "active_conversations": 4,
  "trajectory_progression": [32, 71, 94],
  "momentum_distribution": {
    "exploring": 0.4,
    "stuck": 0.2,
    "launching": 0.3,
    "finishing": 0.1
  },
  "top_domains": [
    "machine learning",
    "healthcare",
    "neural networks"
  ]
}
```

### Get User Profile

```bash
curl -X GET http://localhost:8000/api/profile \
  -H "Authorization: Bearer $TOKEN"
```

**Response:**
```json
{
  "user_id": 1,
  "preferred_momentum_phases": {
    "exploring": 0.6,
    "stuck": 0.2,
    "launching": 0.15,
    "finishing": 0.05
  },
  "topic_clusters": [
    "machine learning",
    "healthcare",
    "ai ethics"
  ],
  "contribution_style": "technical",
  "response_rate": 0.6,
  "trajectory_clarity": 94,
  "session_count": 3,
  "last_updated": "2025-11-22T18:00:00Z"
}
```

### Get Trajectory Data

```bash
curl -X GET http://localhost:8000/api/profile/trajectory \
  -H "Authorization: Bearer $TOKEN"
```

**Response:**
```json
{
  "current_clarity": 94,
  "progression": [
    {
      "session": 1,
      "clarity": 32,
      "timestamp": "2025-11-20T10:00:00Z"
    },
    {
      "session": 2,
      "clarity": 71,
      "timestamp": "2025-11-21T14:00:00Z"
    },
    {
      "session": 3,
      "clarity": 94,
      "timestamp": "2025-11-22T18:00:00Z"
    }
  ],
  "is_persistent_explorer": false,
  "dominant_momentum": "exploring"
}
```

---

## 🔧 System

### Health Check

```bash
curl -X GET http://localhost:8000/api/system/health
```

**Response:**
```json
{
  "status": "healthy",
  "database": "connected",
  "environment": "development"
}
```

### Seed Demo Data (Development Only)

```bash
curl -X POST http://localhost:8000/api/system/seed \
  -H "Authorization: Bearer $TOKEN"
```

**Response:**
```json
{
  "message": "Database seeded successfully",
  "users_created": 4,
  "signals_created": 20,
  "interactions_created": 50
}
```

---

## 🧪 Complete User Flow Example

### 1. Register and Login

```bash
# Register
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "demo@example.com",
    "password": "demo123",
    "name": "Demo User"
  }'

# Login
TOKEN=$(curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "demo@example.com",
    "password": "demo123"
  }' | jq -r '.access_token')

echo "Token: $TOKEN"
```

### 2. Create First Signal

```bash
curl -X POST http://localhost:8000/api/signals \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "signal_text": "Exploring natural language processing for sentiment analysis"
  }'
```

### 3. Get Personalized Surface (Session 1)

```bash
curl -X GET "http://localhost:8000/api/signals/surface?session_number=1" \
  -H "Authorization: Bearer $TOKEN" | jq
```

### 4. Interact with Signals

```bash
# View a signal
curl -X POST http://localhost:8000/api/interactions \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "signal_id": 5,
    "interaction_type": "view",
    "dwell_time_seconds": 60
  }'

# Add contribution
curl -X POST http://localhost:8000/api/contributions \
  -H "Authorization: Bearer $TOKEN" \
  -H "Content-Type: application/json" \
  -d '{
    "signal_id": 5,
    "contribution_text": "I have experience with BERT models. Happy to help!"
  }'
```

### 5. Check Analytics

```bash
# Get session history
curl -X GET http://localhost:8000/api/analytics/sessions \
  -H "Authorization: Bearer $TOKEN" | jq

# Get engagement metrics
curl -X GET http://localhost:8000/api/analytics/engagement \
  -H "Authorization: Bearer $TOKEN" | jq

# Get trajectory
curl -X GET http://localhost:8000/api/profile/trajectory \
  -H "Authorization: Bearer $TOKEN" | jq
```

---

## 📝 JavaScript/Axios Examples

### Setup

```javascript
import axios from 'axios';

const API_BASE_URL = 'http://localhost:8000';

// Create axios instance
const api = axios.create({
  baseURL: API_BASE_URL,
  headers: {
    'Content-Type': 'application/json',
  },
});

// Add auth token to requests
api.interceptors.request.use((config) => {
  const token = localStorage.getItem('token');
  if (token) {
    config.headers.Authorization = `Bearer ${token}`;
  }
  return config;
});
```

### Login

```javascript
async function login(email, password) {
  try {
    const response = await api.post('/api/auth/login', {
      email,
      password,
    });
    
    const { access_token, user } = response.data;
    localStorage.setItem('token', access_token);
    localStorage.setItem('user', JSON.stringify(user));
    
    return user;
  } catch (error) {
    console.error('Login failed:', error.response?.data);
    throw error;
  }
}
```

### Create Signal

```javascript
async function createSignal(signalText) {
  try {
    const response = await api.post('/api/signals', {
      signal_text: signalText,
    });
    
    return response.data;
  } catch (error) {
    console.error('Failed to create signal:', error.response?.data);
    throw error;
  }
}
```

### Get Signal Surface

```javascript
async function getSignalSurface(sessionNumber = 1) {
  try {
    const response = await api.get('/api/signals/surface', {
      params: { session_number: sessionNumber },
    });
    
    return response.data;
  } catch (error) {
    console.error('Failed to get surface:', error.response?.data);
    throw error;
  }
}
```

### Track Interaction

```javascript
async function trackInteraction(signalId, interactionType, dwellTime = null) {
  try {
    const response = await api.post('/api/interactions', {
      signal_id: signalId,
      interaction_type: interactionType,
      dwell_time_seconds: dwellTime,
    });
    
    return response.data;
  } catch (error) {
    console.error('Failed to track interaction:', error.response?.data);
    throw error;
  }
}
```

### Submit Contribution

```javascript
async function submitContribution(signalId, contributionText) {
  try {
    const response = await api.post('/api/contributions', {
      signal_id: signalId,
      contribution_text: contributionText,
    });
    
    return response.data;
  } catch (error) {
    console.error('Failed to submit contribution:', error.response?.data);
    throw error;
  }
}
```

### Get Analytics

```javascript
async function getAnalytics() {
  try {
    const [sessions, engagement, trajectory] = await Promise.all([
      api.get('/api/analytics/sessions'),
      api.get('/api/analytics/engagement'),
      api.get('/api/profile/trajectory'),
    ]);
    
    return {
      sessions: sessions.data,
      engagement: engagement.data,
      trajectory: trajectory.data,
    };
  } catch (error) {
    console.error('Failed to get analytics:', error.response?.data);
    throw error;
  }
}
```

---

## 🐍 Python Examples

### Setup

```python
import requests
from typing import Dict, Any

API_BASE_URL = "http://localhost:8000"

class KrakenClient:
    def __init__(self, base_url: str = API_BASE_URL):
        self.base_url = base_url
        self.token = None
        
    def _headers(self) -> Dict[str, str]:
        headers = {"Content-Type": "application/json"}
        if self.token:
            headers["Authorization"] = f"Bearer {self.token}"
        return headers
```

### Login

```python
def login(self, email: str, password: str) -> Dict[str, Any]:
    response = requests.post(
        f"{self.base_url}/api/auth/login",
        json={"email": email, "password": password},
        headers=self._headers()
    )
    response.raise_for_status()
    
    data = response.json()
    self.token = data["access_token"]
    return data["user"]
```

### Create Signal

```python
def create_signal(self, signal_text: str) -> Dict[str, Any]:
    response = requests.post(
        f"{self.base_url}/api/signals",
        json={"signal_text": signal_text},
        headers=self._headers()
    )
    response.raise_for_status()
    return response.json()
```

### Get Signal Surface

```python
def get_surface(self, session_number: int = 1) -> Dict[str, Any]:
    response = requests.get(
        f"{self.base_url}/api/signals/surface",
        params={"session_number": session_number},
        headers=self._headers()
    )
    response.raise_for_status()
    return response.json()
```

### Usage Example

```python
# Initialize client
client = KrakenClient()

# Login
user = client.login("alice@test.com", "password")
print(f"Logged in as: {user['name']}")

# Create signal
signal = client.create_signal("Exploring quantum computing applications")
print(f"Created signal: {signal['id']}")

# Get surface
surface = client.get_surface(session_number=1)
print(f"Got {surface['total_count']} signals")

# Track interaction
for signal in surface['signals'][:3]:
    client.track_interaction(signal['id'], 'view', dwell_time=30)
    
# Get analytics
analytics = client.get_analytics()
print(f"Trajectory clarity: {analytics['engagement']['trajectory_clarity']}%")
```

---

## 🔍 Testing with Postman

### Import Collection

1. Create new collection: "Kraken API"
2. Add environment variables:
   - `base_url`: `http://localhost:8000`
   - `token`: (will be set after login)

### Pre-request Script (for authenticated endpoints)

```javascript
pm.request.headers.add({
    key: 'Authorization',
    value: 'Bearer ' + pm.environment.get('token')
});
```

### Test Script (for login endpoint)

```javascript
if (pm.response.code === 200) {
    const response = pm.response.json();
    pm.environment.set('token', response.access_token);
    pm.environment.set('user_id', response.user.id);
}
```

---

**Last Updated**: November 22, 2025
