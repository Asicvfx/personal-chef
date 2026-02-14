import sys
import os

# Add the project root to sys.path
sys.path.append(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))

from chef.agent import run_chef_agent

def test_chef():
    thread_id = "test_user_123"
    
    print("\n--- Testing Personal Chef Assistant ---")
    
    # First request
    print("\n[User]: I have eggs, flour, and milk. What can I make?")
    response1 = run_chef_agent("I have eggs, flour, and milk. What can I make?", thread_id=thread_id)
    print(f"\n[Chef]: {response1}")
    
    # Follow-up request to test memory
    print("\n[User]: Can you give me a gluten-free version of that?")
    response2 = run_chef_agent("Can you give me a gluten-free version of that?", thread_id=thread_id)
    print(f"\n[Chef]: {response2}")
    
    print("\n--- Test Complete ---")

if __name__ == "__main__":
    test_chef()
