#!/usr/bin/env python3
"""
A Python script demonstrating how to call a REST API using the requests library.
This example fetches data from the JSONPlaceholder API.
"""

import requests
import json


def fetch_posts():
    """Fetches all posts from the JSONPlaceholder API."""
    url = "https://jsonplaceholder.typicode.com/posts"
    
    try:
        # Make a GET request to the API
        response = requests.get(url)
        
        # Raise an exception for bad status codes
        response.raise_for_status()
        
        # Parse the JSON response
        posts = response.json()
        
        return posts
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None


def fetch_post_by_id(post_id):
    """Fetches a specific post by ID from the JSONPlaceholder API."""
    url = f"https://jsonplaceholder.typicode.com/posts/{post_id}"
    
    try:
        # Make a GET request to the API
        response = requests.get(url)
        
        # Raise an exception for bad status codes
        response.raise_for_status()
        
        # Parse the JSON response
        post = response.json()
        
        return post
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None


def create_post(title, body, user_id):
    """Creates a new post using the JSONPlaceholder API."""
    url = "https://jsonplaceholder.typicode.com/posts"
    data = {
        "title": title,
        "body": body,
        "userId": user_id
    }
    
    try:
        # Make a POST request to the API
        response = requests.post(url, json=data)
        
        # Raise an exception for bad status codes
        response.raise_for_status()
        
        # Parse the JSON response
        new_post = response.json()
        
        return new_post
    except requests.exceptions.RequestException as e:
        print(f"An error occurred: {e}")
        return None


def main():
    """Main function demonstrating various API calls."""
    print("Fetching all posts...")
    posts = fetch_posts()
    if posts:
        print(f"Successfully fetched {len(posts)} posts.")
        print("First post preview:")
        print(json.dumps(posts[0], indent=2))
    
    print("\n" + "="*50 + "\n")
    
    print("Fetching post with ID 1...")
    post = fetch_post_by_id(1)
    if post:
        print("Post details:")
        print(json.dumps(post, indent=2))
    
    print("\n" + "="*50 + "\n")
    
    print("Creating a new post...")
    new_post = create_post(
        title="My New Post",
        body="This is the body of my new post.",
        user_id=1
    )
    if new_post:
        print("New post created successfully:")
        print(json.dumps(new_post, indent=2))


if __name__ == "__main__":
    main()