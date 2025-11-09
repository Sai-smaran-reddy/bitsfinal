from datetime import datetime

def new_repo_doc(name, git_url, insights):
    return {
        "name": name,
        "gitUrl": git_url,
        "insights": insights,
        "createdAt": datetime.utcnow()
    }
