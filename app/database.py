import os
import json
from pathlib import Path

DATABASE_NAME="app-issue.json"
default_data ={"reporter": [], "issues": []}
def init_database():
    '''
        if database file not found then function create default database json file
    '''
    if not Path(DATABASE_NAME).is_file(): 
        with open(DATABASE_NAME,"w") as db:
            json.dump(default_data,db)
            db.close();

def get_database():
    
    with open(DATABASE_NAME,"r") as db:
       
        try:
          
           data = json.load(db)
           data.setdefault("reporter", [])
           data.setdefault("issues", [])

        except json.JSONDecodeError:
            raise json.JSONDecodeError("invalid value")
        
        except FileNotFoundError:
            init_database()
            raise FileNotFoundError("database not found")
        
        finally:
            db.close()
            
    return data

def write(db):
     
     with open(DATABASE_NAME,"w") as f:
           
            try:
              json.dump(db,f)
           
            except json.JSONDecodeError:
                raise json.JSONDecodeError("invalid value")
            
            except FileNotFoundError:
                raise FileNotFoundError("database not found")
            
            finally:
                f.close()

def db_reporter(id=""):
    reporters_list =[]
    
    try:
        reporters_list = get_database().get("reporter",[])

    except json.JSONDecodeError, FileNotFoundError :
        pass

    if  id != "":
        return [reporter for reporter in reporters_list if reporter.get("id") == id]
    else :
        return reporters_list
    
def save(obj,collection_name):
    data = get_database()
    data[collection_name].append(obj.to_Dict())
    write(data)
    