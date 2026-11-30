# from django.test import TestCase
from issues.database import DB_Issues
# Create your tests here.

db= DB_Issues
print(db.getAll())
