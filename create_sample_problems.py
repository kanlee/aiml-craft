"""
Script to populate the database with sample problems for testing.
Run this after starting the backend server.
"""

import requests
import json

API_BASE_URL = "http://localhost:8000"

def create_problem_with_test_cases(problem_data, test_cases):
    """Create a problem and its test cases"""
    try:
        # Create problem
        response = requests.post(f"{API_BASE_URL}/problems/", json=problem_data)
        response.raise_for_status()
        problem = response.json()
        problem_id = problem["id"]
        
        print(f"Created problem: {problem_data['title']}")
        
        # Create test cases
        for test_case in test_cases:
            test_case_data = {
                "problem_id": problem_id,
                "input_data": test_case["input_data"],
                "expected_output": test_case["expected_output"],
                "description": test_case.get("description", "")
            }
            
            response = requests.post(f"{API_BASE_URL}/test-cases/", json=test_case_data)
            response.raise_for_status()
        
        print(f"  Added {len(test_cases)} test cases")
        return problem_id
        
    except Exception as e:
        print(f"Error creating problem {problem_data['title']}: {str(e)}")
        return None

def create_sample_problems():
    """Create sample problems for all categories"""
    
    # LeetCode Problems
    print("Creating LeetCode problems...")
    
    # Two Sum
    two_sum_problem = {
        "title": "Two Sum",
        "description": """Given an array of integers `nums` and an integer `target`, return indices of the two numbers such that they add up to target.

You may assume that each input would have exactly one solution, and you may not use the same element twice.

You can return the answer in any order.

**Example 1:**
- Input: nums = [2,7,11,15], target = 9
- Output: [0,1]
- Explanation: Because nums[0] + nums[1] == 9, we return [0, 1].

**Example 2:**
- Input: nums = [3,2,4], target = 6
- Output: [1,2]

**Constraints:**
- 2 <= nums.length <= 10^4
- -10^9 <= nums[i] <= 10^9
- -10^9 <= target <= 10^9
- Only one valid answer exists.""",
        "problem_type": "leetcode",
        "difficulty": "easy",
        "tags": ["array", "hash-table"],
        "function_signature": "def twoSum(nums, target):\n    # Your code here\n    pass"
    }
    
    two_sum_test_cases = [
        {
            "input_data": "[[2, 7, 11, 15], 9]",
            "expected_output": "[0, 1]",
            "description": "Basic test case"
        },
        {
            "input_data": "[[3, 2, 4], 6]",
            "expected_output": "[1, 2]",
            "description": "Different indices"
        },
        {
            "input_data": "[[3, 3], 6]",
            "expected_output": "[0, 1]",
            "description": "Duplicate numbers"
        }
    ]
    
    create_problem_with_test_cases(two_sum_problem, two_sum_test_cases)
    
    # Valid Parentheses
    valid_parentheses_problem = {
        "title": "Valid Parentheses",
        "description": """Given a string s containing just the characters '(', ')', '{', '}', '[' and ']', determine if the input string is valid.

An input string is valid if:
1. Open brackets must be closed by the same type of brackets.
2. Open brackets must be closed in the correct order.
3. Every close bracket has a corresponding open bracket of the same type.

**Example 1:**
- Input: s = "()"
- Output: true

**Example 2:**
- Input: s = "()[]{}"
- Output: true

**Example 3:**
- Input: s = "(]"
- Output: false""",
        "problem_type": "leetcode",
        "difficulty": "easy",
        "tags": ["string", "stack"],
        "function_signature": "def isValid(s):\n    # Your code here\n    pass"
    }
    
    valid_parentheses_test_cases = [
        {
            "input_data": '"()"',
            "expected_output": "True",
            "description": "Simple parentheses"
        },
        {
            "input_data": '"()[]{}"',
            "expected_output": "True",
            "description": "Multiple bracket types"
        },
        {
            "input_data": '"(]"',
            "expected_output": "False",
            "description": "Mismatched brackets"
        },
        {
            "input_data": '"([)]"',
            "expected_output": "False",
            "description": "Wrong order"
        }
    ]
    
    create_problem_with_test_cases(valid_parentheses_problem, valid_parentheses_test_cases)
    
    # Longest Substring Without Repeating Characters
    longest_substring_problem = {
        "title": "Longest Substring Without Repeating Characters",
        "description": """Given a string s, find the length of the longest substring without repeating characters.

**Example 1:**
- Input: s = "abcabcbb"
- Output: 3
- Explanation: The answer is "abc", with the length of 3.

**Example 2:**
- Input: s = "bbbbb"
- Output: 1
- Explanation: The answer is "b", with the length of 1.

**Example 3:**
- Input: s = "pwwkew"
- Output: 3
- Explanation: The answer is "wke", with the length of 3.

**Constraints:**
- 0 <= s.length <= 5 * 10^4
- s consists of English letters, digits, symbols and spaces.""",
        "problem_type": "leetcode",
        "difficulty": "medium",
        "tags": ["string", "sliding-window", "hash-table"],
        "function_signature": "def lengthOfLongestSubstring(s):\n    # Your code here\n    pass"
    }
    
    longest_substring_test_cases = [
        {
            "input_data": '"abcabcbb"',
            "expected_output": "3",
            "description": "Standard case"
        },
        {
            "input_data": '"bbbbb"',
            "expected_output": "1",
            "description": "All same characters"
        },
        {
            "input_data": '"pwwkew"',
            "expected_output": "3",
            "description": "Mixed characters"
        },
        {
            "input_data": '""',
            "expected_output": "0",
            "description": "Empty string"
        }
    ]
    
    create_problem_with_test_cases(longest_substring_problem, longest_substring_test_cases)
    
    # ML Problems
    print("\\nCreating ML problems...")
    
    # Linear Regression Implementation
    linear_regression_problem = {
        "title": "Implement Linear Regression from Scratch",
        "description": """Implement a simple linear regression class from scratch using only NumPy.

Your class should have the following methods:
- `__init__(self)`: Initialize the model
- `fit(self, X, y)`: Train the model using gradient descent
- `predict(self, X)`: Make predictions on new data
- `score(self, X, y)`: Return R² score

The class should use gradient descent with learning rate 0.01 and 1000 iterations.

**Requirements:**
- Use only NumPy (no sklearn)
- Implement gradient descent
- Handle bias term
- Return R² score for evaluation

**Example Usage:**
```python
model = LinearRegression()
model.fit(X_train, y_train)
predictions = model.predict(X_test)
score = model.score(X_test, y_test)
```""",
        "problem_type": "ml",
        "difficulty": "medium",
        "tags": ["machine-learning", "regression", "gradient-descent", "numpy"],
        "function_signature": """import numpy as np

class LinearRegression:
    def __init__(self):
        # Your code here
        pass
    
    def fit(self, X, y):
        # Your code here
        pass
    
    def predict(self, X):
        # Your code here
        pass
    
    def score(self, X, y):
        # Your code here
        pass"""
    }
    
    linear_regression_test_cases = [
        {
            "input_data": "np.array([[1], [2], [3], [4]]), np.array([2, 4, 6, 8])",
            "expected_output": "1.0",
            "description": "Perfect linear relationship - should get R² ≈ 1.0"
        }
    ]
    
    create_problem_with_test_cases(linear_regression_problem, linear_regression_test_cases)
    
    # K-Means Clustering
    kmeans_problem = {
        "title": "Implement K-Means Clustering",
        "description": """Implement K-Means clustering algorithm from scratch.

Your function should:
1. Initialize k centroids randomly
2. Assign each point to the nearest centroid
3. Update centroids based on assigned points
4. Repeat until convergence or max iterations reached
5. Return final centroids and cluster assignments

**Function Signature:**
```python
def kmeans(data, k, max_iters=100, random_seed=42):
    # Returns: (centroids, assignments)
    pass
```

**Parameters:**
- `data`: numpy array of shape (n_samples, n_features)
- `k`: number of clusters
- `max_iters`: maximum number of iterations
- `random_seed`: for reproducible results

**Returns:**
- `centroids`: numpy array of shape (k, n_features)
- `assignments`: numpy array of shape (n_samples,) with cluster labels""",
        "problem_type": "ml",
        "difficulty": "hard",
        "tags": ["machine-learning", "clustering", "unsupervised", "numpy"],
        "function_signature": """import numpy as np

def kmeans(data, k, max_iters=100, random_seed=42):
    # Your code here
    pass"""
    }
    
    kmeans_test_cases = [
        {
            "input_data": "np.array([[1, 1], [2, 2], [8, 8], [9, 9]]), 2",
            "expected_output": "2",
            "description": "Simple 2-cluster test - should return 2 distinct clusters"
        }
    ]
    
    create_problem_with_test_cases(kmeans_problem, kmeans_test_cases)
    
    # System Design Problems
    print("\\nCreating System Design problems...")
    
    # Design a URL Shortener
    url_shortener_problem = {
        "title": "Design a URL Shortener (like bit.ly)",
        "description": """Design a URL shortening service like bit.ly or tinyurl.com.

**Requirements:**
1. **Functional Requirements:**
   - Shorten long URLs to short URLs
   - Redirect short URLs to original long URLs
   - Custom aliases (optional)
   - URL expiration (optional)
   - Analytics (click tracking)

2. **Non-Functional Requirements:**
   - Handle 100M URLs shortened per month
   - Read:Write ratio of 100:1
   - Service should be highly available
   - Minimal latency for redirects
   - Data should be persistent

3. **Questions to Address:**
   - How would you generate short URLs?
   - What database would you use?
   - How would you handle caching?
   - How would you scale the system?
   - How would you handle analytics?

**Deliverables:**
- High-level system architecture
- Database schema design
- API design
- Algorithm for URL encoding/decoding
- Scaling strategy""",
        "problem_type": "system_design",
        "difficulty": "medium",
        "tags": ["system-design", "scalability", "databases", "caching", "web-services"]
    }
    
    create_problem_with_test_cases(url_shortener_problem, [])
    
    # Design a Chat System
    chat_system_problem = {
        "title": "Design a Real-time Chat System",
        "description": """Design a real-time chat system like WhatsApp or Slack.

**Requirements:**
1. **Functional Requirements:**
   - Send and receive messages in real-time
   - Support for group chats
   - Message history
   - Online/offline status
   - Message delivery status (sent, delivered, read)
   - File/media sharing

2. **Non-Functional Requirements:**
   - Support 50M daily active users
   - Real-time messaging (low latency)
   - 99.9% availability
   - Messages should be persistent
   - End-to-end encryption (optional)

3. **Scale Estimates:**
   - 50M DAU, each user sends 20 messages/day
   - 1B messages per day
   - Message size: 100 bytes average
   - Storage: 100 GB per day

**Questions to Address:**
- How would you handle real-time messaging?
- What would be your database design?
- How would you handle message ordering?
- How would you scale to support millions of users?
- How would you handle message delivery guarantees?

**Deliverables:**
- System architecture diagram
- Database schema
- API design
- Real-time communication strategy
- Scaling approach""",
        "problem_type": "system_design",
        "difficulty": "hard",
        "tags": ["system-design", "real-time", "messaging", "websockets", "scalability", "databases"]
    }
    
    create_problem_with_test_cases(chat_system_problem, [])
    
    # Design a Social Media Feed
    social_media_problem = {
        "title": "Design a Social Media News Feed",
        "description": """Design a news feed system for a social media platform like Facebook or Twitter.

**Requirements:**
1. **Functional Requirements:**
   - Users can post updates (text, images, videos)
   - Users can follow other users
   - Generate news feed for each user
   - Support likes and comments
   - Timeline should show recent posts from followed users

2. **Non-Functional Requirements:**
   - 300M monthly active users
   - Each user follows 200 people on average
   - 300 posts generated per second
   - Feed generation should be fast (<200ms)
   - System should be highly available

3. **Scale Considerations:**
   - Read-heavy system (100:1 read:write ratio)
   - Some users have millions of followers (celebrities)
   - Feed should be personalized and relevant

**Key Challenges:**
- How to generate feed efficiently for users with many followers?
- How to handle celebrity users with millions of followers?
- How to rank posts in the feed?
- How to handle the fanout problem?

**Deliverables:**
- High-level architecture
- Database design
- Feed generation algorithm
- Caching strategy
- Handling celebrity users""",
        "problem_type": "system_design",
        "difficulty": "hard",
        "tags": ["system-design", "social-media", "scalability", "caching", "databases", "algorithms"]
    }
    
    create_problem_with_test_cases(social_media_problem, [])
    
    print("\\nSample problems created successfully!")
    print("\\nTo test the application:")
    print("1. Start the backend: cd backend && python main.py")
    print("2. Start the frontend: cd frontend && streamlit run app.py")

if __name__ == "__main__":
    create_sample_problems()