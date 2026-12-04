from apps.desk.alpha import fun1 # FQN
print("fun1 imported successfully!")
from apps.desk.alpha import fun1 # RN
print("fun1 imported successfully!")



from apps.desk.beta import fun2 # FQN
print("fun2 imported successfully")
from apps.desk.beta import fun2 # RN
print("fun2 imported successfully")



from apps.web.delta import fun3 # FQN
print("fun3 imported successfully!")
from apps.web.delta import fun3 # RN
print("fun3 imported successfully!")




from apps.mobile.omega import fun4 # FQN
print("fun4 imported successfully")
from apps.mobile.omega import fun4 # RN
print("fun4 imported successfully")

import apps.desk.alpha
apps.desk.alpha.fun1()