from fastapi import FastAPI
import pandas as pd

app = FastAPI()


# endpoint -> "pintu" yang akan menghandle request dengan spec:
# HTTP function -> GET
# URL -> / (Halaman utama/main page)

@app.get("/")

def handleGetAll():
    #doing process
    return {"msg": "hello world"}



#endpoint 2 -> handle request get data dari csv
@app.get("/data")
def handleGetData():
    # Loading Data
    df = pd.read_csv("bikeshare_trips.csv")
    df = df.dropna()

    # return respons dalam bentuk dictonary
    return {
        "data": df.to_dict(orient="records")
    }


#endpoint 3 -> handle request get data dari csv by trip_id
# function -> get
#url -> /data/{trip_id}
# example -> www.example.com/data/1900021

@app.get("/data/{trip_id}")
def handleGetTrip(trip_id : int):
    # Loading Data
    df = pd.read_csv("bikeshare_trips.csv")
    df = df.dropna()

    # filter data by trip_id
    df = df.query(f"trip_id == {trip_id}")


    # return respons dalam bentuk dictonary
    return {
        "data": df.to_dict(orient="records")
    }