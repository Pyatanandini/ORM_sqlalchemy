from fastapi import (FastAPI,
                     Request)
from sqlal_session_maker import SessionMaker
from models import IMDB


app = FastAPI()
session = SessionMaker().get_session()
@app.put('/insert-data-into-db')
async def insert_data_into_db(request:Request):
    _data = await request.json()
    session_obj = session()
    for rec in _data:
        print('rec ------> ', rec)
        session_obj.add(IMDB(
                IMDB_id = rec['_id']['$oid'],
                genre = str(rec['genre']),
                director = rec['director'],
                name = rec['name'],
                imdb_score = rec['imdb_score'],
                popularity = rec['99popularity']
        ))
        session_obj.commit()
    session_obj.close()
    return {'message': 'success'}


@app.get("/get-details/{_id}")
def get_details(_id):
    session_obj=session()
    res = session_obj.query(IMDB).filter_by(_id=_id).all()
    print(res)
    res_data = [(rec.IMDB_id, rec.genre, rec.director, rec.name, rec.popularity, rec.imdb_score)
              for rec in res]
    session_obj.close()
    return res_data


@app.post("/update-details/{__id}")
async def update_details(__id: int, request: Request):
    session_obj = session()
    data = await request.json()

    record = session_obj.query(IMDB).filter_by(_id=__id).first()

    if record:
        record.IMDB_id = data.get("IMDB_id", record.IMDB_id)
        record.genre = data.get("genre", record.genre)
        record.director = data.get("director", record.director)
        record.name = data.get("name", record.name)
        record.imdb_score = data.get("imdb_score", record.imdb_score)
        record.popularity = data.get("popularity", record.popularity)

        session_obj.commit()
        session_obj.close()
        return {"message": "updated"}

    session_obj.close()
    return {"message": "not found"}

@app.delete("/delete-details/{__id}")
def delete_details(__id: int):
    session_obj = session()
    record = session_obj.query(IMDB).filter_by(_id=__id).first()

    if record:
        session_obj.delete(record)
        session_obj.commit()
        session_obj.close()
        return {"message": "deleted"}

    session_obj.close()
    return {"message": "not found"}





if __name__ == '__main__':
    app.run(debug=True)


