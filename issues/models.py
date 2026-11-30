from django.db import models

from abc import ABC, abstractmethod
from datetime import datetime

'''
Base Entity Class
'''
class BaseEntity(ABC):
    @abstractmethod

    def validate(self):
        pass

    def to_Dict(self):
        return {
            key : value for key,value in self.__dict__.items()
        }

'''
Reporter Model 
'''
class Reporter (BaseEntity):
    def __init__(self, id, name, email, team):
       
        self.id = id
        self.name = name
        self.email = email
        self.team = team
     
    def validate(self):
         if not self.name:
             raise ValueError("Name cannot be empty")
         
         if '@' not in self.email:
             raise ValueError("Invalid Email")
         
class Issues(BaseEntity):
    def __init__(self, id, title, description, status, priority, reporter_id):
        
        self.id = id
        self.title = title
        self.description = description
        self.status = status
        self.priority = priority
        self.reporter_id = reporter_id
        self.created_at = str(datetime.now())

    def validate(self):
        if not self.title:
            raise ValueError("title cannot be empty")

        if str(self.priority).lower() not in {'critical','low'}:
            raise ValueError("invalid priority")

        if str(self.status).lower() not in {'open','closed'}:
                    raise ValueError("invalid priority")
                
    def describe(self):
         return f"{self.title} {self.priority}"

class CriticalIssue(Issues):

     def describe(self):
        return f"URGENT {self.title} — needs immediate attention"

class LowPriorityIssue(Issues):

     def describe(self):
          return f"{self.title} - low priority, handle when free"
