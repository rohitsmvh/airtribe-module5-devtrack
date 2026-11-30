import json
from issues.models import Reporter, Issues, CriticalIssue, LowPriorityIssue
from issues.database import DB_Reporter, DB_Issues
from django.shortcuts import render
from django.http import JsonResponse
from django.views.decorators.csrf import csrf_exempt
from datetime import datetime

# Create your views here.

@csrf_exempt
def reporter_view(request):
    db = DB_Reporter()
    reporter_list = db.getAll() 
    id= int((request.GET.get('id',0)))
    if request.method == "GET":
        
        if request.GET.get('id',None)!=None:
            try:
                reporter = [reporter for reporter in reporter_list if reporter.get('id',) == id]
                if reporter:
                    return JsonResponse(reporter, safe=False)
                else:
                    return JsonResponse({"error": "Reporter not found"}, status=404)
            except Exception as e :
                return JsonResponse({"error": str(e)}, status=500)
        else:
            return JsonResponse(reporter_list, safe=False)
            

    if request.method == "POST":
        try:
            payload = json.loads(request.body)
            
            reporter = Reporter(
                id = payload.get("id",""),
                name = payload.get("name",""),
                email = payload.get("email",""),
                team = payload.get("team",""),
            )
            # check if id is empty generate id
            if  not reporter.id  :
               reporter.id = max(
                    (r.get("id", 0) for r in reporter_list if isinstance(r.get("id",0), int)),
                    default=0,
                ) + 1
               
        
            reporter.validate()
            result = db.save(reporter)
            return JsonResponse(reporter.to_Dict(), status=201)
       
        except (json.JSONDecodeError, ValueError) as e:
            return JsonResponse({"error": str(e)}, status=400)
        
        except Exception as e:
            return JsonResponse({"error": f"Server error: {str(e)}"}, status=500)
    
    return JsonResponse({"error": "method  not allowed"}, status=404)

@csrf_exempt
def issues_view(request):
    db_issue = DB_Issues()
    issues_list = db_issue.getAll()
    
    id= int((request.GET.get('id',0)))
    status=request.GET.get("status",None)

    if request.method == "GET":
        if request.GET.get('id',None) !=None :
            issue = [issue for issue in issues_list if issue.get("id",0) == id ]
            if issue:
                return JsonResponse(issue, safe=False, status=200)
            else:
                return JsonResponse({"error": "issue  not found"}, status = 404)
       
        elif status !=None:
            issue = [issue for issue in issues_list if str(issue.get("status","")).lower() == str(status).lower()]
            return JsonResponse(issue,safe=False, status = 200)
            # if issue !=None:
            #     return JsonResponse(issue,safe=False, status = 200)
            
            # else:
            #     return JsonResponse({"error": "issue  not found"}, status = 404)
        
        else:
           return JsonResponse(issues_list,safe=False, status = 200)
        
        
        
    
    elif request.method =="POST":
        try:
           
            payload = json.loads(request.body)
            
            issue = (
            CriticalIssue
            if payload.get("priority", "").lower() == "critical"
            else LowPriorityIssue
            )

            entity = issue(
                    id = payload.get("id",0),
                    title = payload.get("title",""),
                    description=payload.get("description",""),
                    status=payload.get("status",""),
                    priority=payload.get("priority",""),
                    reporter_id=payload.get("reporter_id",0),   
                    )
            
             # check if id is empty generate id
            if  not entity.id  :
                entity.id = max(
                    (r.get("id", 0) for r in issues_list if isinstance(r.get("id",0), int)),
                    default=0,
                ) + 1
                           
            entity.validate();
            result = db_issue.save(entity)
           
            # add message in entity
            entity.__dict__.update({"message": str(entity.describe())})

            return JsonResponse(entity.to_Dict(), safe=False,status = 200)
        
        except (json.JSONDecodeError, ValueError) as e:
                return JsonResponse({"error": str(e)}, status=400)
        except Exception as e:
               return JsonResponse({"error": f"Server error: {str(e)}"}, status=500)

    return JsonResponse({"error": "method  not allowed"}, status=404)
