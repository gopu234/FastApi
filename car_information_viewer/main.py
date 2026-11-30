from fastapi import FastAPI, Query, Path, HTTPException, status, Body
from fastapi.encoders import jsonable_encoder
from database import carsList
from model.car import Car
from typing import Dict, List, Optional

app = FastAPI()

@app.get("/")
def root():
    """Root endpoint for the API."""
    return {"message": "Welcome to the Car Information Viewer API"}

@app.get("/cars" , response_model=List[Dict[str, Car]])
def get_cars(noOfCars: Optional[str] = Query("10", max_length=2)):
    """Get all cars."""
    response=[]
    for id,car in list(carsList.items()) [:int(noOfCars)]:
        to_add ={}
        to_add[str(id)]= car
        response.append(to_add)

    return response

@app.get("/car/{id}", response_model=Car)
def get_car(id: int = Path(..., ge=0,le=10000)):
    print(f"In get_car for id {id}")
    """Get a single car by its ID."""
    car = carsList.get(id)
    if not car:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Could Not Find the car {id}")
    return car

@app.post("/cars", status_code=status.HTTP_201_CREATED)
def add_cars(inputcars_list:List[Car], min_id: Optional[int] = Body(0)):
    if len(inputcars_list) < 1:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=f"Could Not Add cars")
    
    min_id = len(carsList.values()) + min_id

    for car in inputcars_list:
        carsList[min_id]=car
        min_id += 1 
    return {"message": f"Successfully added {len(inputcars_list)} cars"}

@app.put("/car/{id}", response_model=Dict[str, Car])
def update_car(id: int, car: Car = Body(...)):
    """Update an existing car by its ID."""
    stored = carsList.get(id)
    if not stored:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Could Not Find the car {id}")
    stored_car = stored if isinstance(stored, Car) else Car(**stored)
    updates = car.model_dump(exclude_unset=True)
    updated_car = stored_car.model_copy(update=updates)
    carsList[id] = jsonable_encoder(updated_car)
    return {str(id): carsList[id]}

@app.delete("car/{id}")
def delete_car(id: int = Path(..., ge=0,le=10000)):
    """Delete a car by its ID."""
    stored = carsList.get(id)
    if not stored:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail=f"Could Not Find the car {id}")
    del carsList[id]
    return {"message": f"Successfully deleted the car {id}"}
    
    

