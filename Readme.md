clone the git repository

#add venv (devtrack)
python3 -m venv venv

#activate virtual environment 
source /venv/Scripts/activate

#for visual code
source /venv/Scripts/Activate.ps1

#install python package
pip install -r requirements.txt

#run command to start server
python3 manage.py runserver

#create reporter

    method:POST
    http://127.0.0.1:8000/api/reporters/
    #success 
    {
        "id": 0,
        "name": "Repoter-name",
        "email": "reporter@gmail.com",
        "team": "dev"
    }
    #failure 
    {
        "id": 0,
        "name": "",
        "email": "reportergmail.com",
        "team": "dev"
    }

#get reporeter by id
    #success
    method:GET
    http://127.0.0.1:8000/api/reporters/1

    #failure
    method:GET
    http://127.0.0.1:8000/api/reporters/0

#get reporeter list
    method:GET
    http://127.0.0.1:8000/api/reporters/

#Create Issues
    method: POST
    http://127.0.0.1:8000/api/issues/
    
    #success
    {
    "id": "",
    "title": "Login button not working on mobile",
    "description": "Users on iOS 17 cannot tap the login button",
    "status": "open",
    "priority": "",
    "reporter_id": 1
    }

    #failuer
    {
    "id": "",
    "title": "",
    "description": "Users on iOS 17 cannot tap the login button",
    "status": "",
    "priority": "",
    "reporter_id": 1
    }

#get issue by id
    method: GET
    #success
    http://127.0.0.1:8000/api/issues?id=1
    
    #failuer
    http://127.0.0.1:8000/api/issues?id=0

#get issues by status
    #success
    method: GET 
    http://127.0.0.1:8000/api/issues?status=open

    #failuer
    method: GET 
    http://127.0.0.1:8000/api/issues?status=not