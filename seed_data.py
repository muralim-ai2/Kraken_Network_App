import requests
import random
import time

API_URL = "http://127.0.0.1:8000/api"

# Mock Users (ID 1 is Alice, 2 Bob, 3 Charlie, 4 David)
USERS = [
    {"id": 1, "name": "Alice"},
    {"id": 2, "name": "Bob"},
    {"id": 3, "name": "Charlie"},
    {"id": 4, "name": "David"}
]

SIGNALS = [
    {"content": "Exploring new ways to visualize high-dimensional data for my thesis.", "user_id": 1},
    {"content": "Stuck on a weird race condition in my Rust async runtime. Any experts?", "user_id": 2},
    {"content": "Just shipped the beta for our new collaborative canvas tool!", "user_id": 3},
    {"content": "Looking for co-founders interested in decentralized social protocols.", "user_id": 4},
    {"content": "Reading about agentic workflows and how to orchestrate them effectively.", "user_id": 1},
    {"content": "Debugging a memory leak in our Kubernetes cluster. It's painful.", "user_id": 2},
    {"content": "Launching a newsletter about sustainable tech architecture.", "user_id": 3},
    {"content": "Wondering if anyone has experience with vector databases in production?", "user_id": 4},
    {"content": "Finishing up the documentation for our open source library.", "user_id": 1},
    {"content": "Optimizing our React render cycles, got a 20% perf boost!", "user_id": 2},
]

def seed_data():
    print("🌱 Seeding data...")
    
    # 0. Seed Users
    print("  Creating users...")
    try:
        resp = requests.post(f"{API_URL}/auth/seed")
        if resp.status_code == 200:
            print("  ✅ Users seeded")
        else:
            print(f"  ⚠️ Failed to seed users: {resp.text}")
    except Exception as e:
        print(f"  ⚠️ Error seeding users: {e}")

    # 1. Create Signals
    created_signals = []
    print("\n📡 Creating signals...")
    for s in SIGNALS:
        # Login as user (mock auth uses user_id as token)
        headers = {
            "Authorization": f"Bearer {s['user_id']}",
            "X-Mock-User-Id": str(s['user_id'])
        }
        
        try:
            resp = requests.post(f"{API_URL}/signals/", json={"content": s["content"]}, headers=headers)
            if resp.status_code == 200:
                data = resp.json()
                print(f"  ✅ Created signal by User {s['user_id']}: {data['id']}")
                created_signals.append(data)
            else:
                print(f"  ❌ Failed to create signal: {resp.status_code} - {resp.text}")
        except Exception as e:
            print(f"  ❌ Error: {e}")
            
    # 2. Create Interactions (Random views/clicks)
    print("\n🎲 Simulating interactions...")
    if not created_signals:
        print("  ⚠️ No signals created, skipping interactions.")
    else:
        for _ in range(20):
            user = random.choice(USERS)
            signal = random.choice(created_signals)
            
            # Don't interact with own signal
            if user['id'] == signal['author_id']:
                continue
                
            headers = {
                "Authorization": f"Bearer {user['id']}",
                "X-Mock-User-Id": str(user['id'])
            }
            
            interaction_type = random.choice(["view", "view", "view", "click"])
            
            try:
                requests.post(f"{API_URL}/interactions/", json={
                    "signal_id": signal['id'],
                    "interaction_type": interaction_type
                }, headers=headers)
                print(f"  User {user['id']} {interaction_type}ed Signal {signal['id']}")
            except:
                pass

    print("\n💬 Simulating chats...")
    # Create a conversation for the first signal (Alice's)
    if created_signals:
        first_signal = created_signals[0] # Alice's signal
        # Bob talks to Alice
        bob_id = 2
        alice_id = 1
        
        conversation_msgs = [
            "Hey Alice, this looks super interesting! Have you tried t-SNE?",
            "Yes! But I'm finding UMAP preserves global structure better.",
            "Agreed. Maybe we can collaborate on a benchmark?",
            "That would be awesome. Let's touch base next week."
        ]
        
        headers_bob = {"Authorization": f"Bearer {bob_id}", "X-Mock-User-Id": str(bob_id)}
        headers_alice = {"Authorization": f"Bearer {alice_id}", "X-Mock-User-Id": str(alice_id)}
        
        for i, msg in enumerate(conversation_msgs):
            sender_headers = headers_bob if i % 2 == 0 else headers_alice
            try:
                # We need to send valid headers. 
                # Note: Signal author needs to be in loop.
                requests.post(f"{API_URL}/chat/", json={
                    "signal_id": first_signal['id'],
                    "content": msg
                }, headers=sender_headers)
                print(f"  Sent message: {msg[:20]}...")
            except Exception as e:
                print(f"  Error sending message: {e}")
            
    print("\n✨ Seeding complete!")

if __name__ == "__main__":
    seed_data()
