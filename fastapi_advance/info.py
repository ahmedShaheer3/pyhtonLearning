# this is mental model of SQL alchemy ORM is uses unit of work it first gets everyhting in statiing them commit on single netwrok call
# it allow youto stage 5 insert across 3 atbles and then commit on single netwrok call ? For prisma we need  the transtaction for that
# but here its free beacuse sql alchemy is designed like this but then we need to fetch the new data
# like 
# session.add(user) # this will stage the insert
# session.commit() # this will commit the transaction and save the data to the db
# session.refresh(user)

# Depends() only fires inside route handler functions — places where FastAPI processes the function signature. 
# Your service functions are plain Python functions that FastAPI never sees or processes:
# getting user by id
# @user_router.get("/{user_id}",response_model=UserPublic)
# def get_user(user_id:UUID, session: SessionDep):
#     return service.get_user_by_id(session, user_id)
# Depend() only work on fastapi signature function nor nromal python functions

# __pycache__ is Python's compiled bytecode cache. When Python imports a .py file, it compiles it to bytecode (.pyc files) and saves them in __pycache__/ so the next import is faster — it skips the compilation step.
# It's like Node's node_modules/.cache — generated automatically, never edit it, never commit it.