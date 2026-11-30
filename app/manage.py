
import database as db_issue
from issues.models import Reporter, Issues

print(db_issue.init_database())
# # print(db_issue.get_database())
# db=db_issue.get_database()
# db_issue.write(dict(db))
obj = Reporter("","Rohit","rohit@gmail.com",[])
db_issue.save(obj=obj,collection_name="reporter")