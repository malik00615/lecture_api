from fastapi import FastAPI, HTTPException
import psycopg2
import pandas as pd

# create FastAPI object
app = FastAPI()


def getConnection():
    # create connection
    conn = psycopg2.connect(
        dbname="neondb", user="neondb_owner", password="npg_sLfVg8iW4EwO",
        host="ep-steep-water-a102fmjl-pooler.ap-southeast-1.aws.neon.tech",
    )
    return conn

#bikin endpoint
@app.get('/')
#function handler
async def getWelcome():
    return {
        "msg": "sample-fastapi-pg"
    }

#endpoint untuk ngambil data profile
@app.get('/profiles')
async def getProfiles():
    # connect ke db 
    conn = getConnection()

    # ambil database menggunakan pandas
    df  = pd.read_sql("select * from profiles", conn)
    
    # kasih response
    return df.to_dict(orient="records")


#endpoint untuk ngambil profile dengan filter
@app.get('/profiles/{id}')
async def getProfileById(id : int):
     # connect ke db 
    conn = getConnection()
   # ambil database menggunakan pandas
    df  = pd.read_sql(f"select * from profiles where id = {id}", conn)

    # cek jika data kosong, kasis error 404
    if len(df) == 0 :
        raise HTTPException(status_code=404, detail="Data tidak ditemukan!")
    
    # kasih response
    return df.to_dict(orient="records")


# @app.post(...)
# async def createProfile():
#     pass


# @app.patch(...)
# async def updateProfile():
#     pass


# @app.delete(...)
# async def deleteProfile():
#     pass
