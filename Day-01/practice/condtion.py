
# Take input from user
env=input("Enter the Env :-")
print(env)

if env == "prod":
    print("This is Production, Do not Deploy")
elif env == "qa":
    print("This is Quality Env, Do testing")
else:
    print("Safe to Deploy....")