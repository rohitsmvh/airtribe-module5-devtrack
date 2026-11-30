import json
from abc import ABC, abstractmethod
from issues.models import Reporter, Issues
from pathlib import Path

class DB_Base(ABC):
    
    @abstractmethod
    def get(self,id=None):
        pass

    @abstractmethod
    def getAll(self):
        pass
    
    @abstractmethod
    def save(self):
        pass


class DB_Reporter(DB_Base):
    
    DATABASE_NAME = "reporter.json"
    default_data =[]
    
    def __init__(self):
        if not Path.is_file(self.DATABASE_NAME):
            with open(self.DATABASE_NAME,"w") as f:
                json.dump(self.default_data,f)
                f.close()

    def get(self,id):
        if id:
            for reporter in self.getAll() :
                if reporter.get("id") == id : return reporter
            return None

    def getAll(self):
        try:
            with open(self.DATABASE_NAME,"r") as f:
                data = json.load(f) 
                return data
                
        except (Exception,FileNotFoundError,json.JSONDecodeError):
            return self.default_data
        
        finally:
            f.close()

    def save(self, entity):
        
        reporters = self.getAll()
        data_index =-1 ;
        
        for index, reporter in enumerate(reporters):
            if reporter.get("id","") == entity.id:
                data_index = index
                break;
        
        if data_index ==-1:
            reporters.append(entity.to_Dict())
        else : 
            reporters[data_index] = entity.to_Dict()

        try:
            with open(self.DATABASE_NAME,"w") as f:
                json.dump(reporters,f)
                return 1
        except :
            return 0


class DB_Issues(DB_Base):
    
    DATABASE_NAME = "issues.json"
    default_data =[]
    
    def __init__(self):
        if not Path.is_file(self.DATABASE_NAME):
            with open(self.DATABASE_NAME,"w") as f:
                json.dump(self.default_data,f)
                f.close()

    def get(self,id):
        if id:
            for issue in self.getAll() :
                if issue.get("id") == id : return issue
            return None

    def getAll(self):
        try:
            with open(self.DATABASE_NAME,"r") as f:
                data = json.load(f) 
                return data
                
        except (Exception,FileNotFoundError,json.JSONDecodeError):
            return self.default_data
        
        finally:
            f.close()

    def save(self, entity):
        
        issues_list = self.getAll()
        data_index =-1 ;
        
        for index, issue in enumerate(issues_list):
            if issue.get("id","") == entity.id:
                data_index = index
                break;
        
        if data_index ==-1:
            issues_list.append(entity.to_Dict())
        else : 
            issues_list[data_index] = entity.to_Dict()

        try:
            with open(self.DATABASE_NAME,"w") as f:
                json.dump(issues_list,f)
                return 1
        except :
            return 0
