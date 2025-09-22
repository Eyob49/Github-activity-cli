import sys
import urllib.request
import urllib.error
import json


def main():
    
    if len(sys.argv) != 2:
        print("Usage: python github_activity.py <username>")
        sys.exit(1)

    username = sys.argv[1].strip()
    headers = {"User-Agent": "GitHub-Activity-CLI/1.0"}
    url =  f"https://api.github.com/users/{username}/events"
    request = urllib.request.Request(url, headers=headers)
    try:
        with urllib.request.urlopen(request) as response:
            response_text = response.read().decode("utf-8")
            events = json.loads(response_text)
            if not events:
                print(f"No recent activity found for user '{username}'")
                sys.exit(0)
            return events
            
    except urllib.error.URLError:
        print("Failed to connect to GitHub API")
        sys.exit(1)
    except urllib.error.HTTPError as e:
        print(f"HTTP error: {e.code} - {e.reason}")
    except json.JSONDecodeError:
        print("Invalid response from Github API")
        sys.exit(1)


def format_event(events, username):
    print(f'Recent activity for {username}:')
    for event in events[:10]:
        event_type = event.get('type')
        repo_name = event['repo']['name']
        if event_type == "PushEvent" and len(event['payload']['commits']) > 0:
                commits = event['payload']['commits']
                print(f"📦  Pushed {len(commits)} commit(s) to {repo_name}")
        elif event_type == 'WatchEvent':
            print(f"⭐ Starred repository: {repo_name}")
        elif event_type == 'IssuesEvent':
            action = event['payload']['action']
            print(f"🐛 {action.capitalize()} issue in {repo_name}")
        else:
            print(f"🔔 {event_type} in {repo_name}")
if __name__ == "__main__":
    events = main()
    username = sys.argv[1].strip()
    format_event(events, username)

    