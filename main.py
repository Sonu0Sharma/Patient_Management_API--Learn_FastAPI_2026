from fastapi import FastAPI , Path, HTTPException, Query
import json
from models import Patient, PatientUpdate
from fastapi.responses import JSONResponse



# instance of fastapi class
app = FastAPI()


# helper/utility function
def load_data():
    with open("patients.json","r") as f:
        data = json.load(f)

    return data


def save_data(data):
    with open('patients.json','w') as f:
        json.dump(data, f, indent=2)






# C.R.U.D

# C.R.U.D   --->    Retrieve APIs
# API routes
@app.get("/")
def greet():
    return JSONResponse(
    status_code=200,
    content={
        "status": "Backend activated successfully!",
        "message": "Patient Management System API.",
    },
)

@app.get("/about")
def about():
    return {'message':'Fully functional API to manage your patients record'}


@app.get("/view")
def view():
    data = load_data()
    return data


@app.get("/view/{id}")
def view_patient(id: str = Path(description="Patient's ID", examples=["P001"])):
    data = load_data()
    if id in data:
        return id, data[id]

    raise HTTPException(status_code=404, detail="Patient detail not found")


# better approach for dictionary lookup - dict has an internal hash table of keys - O(1)
# if id in data:
#     return data[id]


# Query parameter - to send filtered data to client
#
#                   |--- Sorting based on feature (weight, height, BMI)
# Sort Patients ----|
#                   |--- Order of Sorting (Ascending / Descending)


@app.get("/sort")
def sort_patient(sort_by:str = Query(description="sort on the basis of: (height, weight, bmi)"),
                    order:str = Query("asc", description="sorting order: (asc, desc)")):
    
    valid_fields = ['height', 'weight', 'bmi']
    sort_order = True if order == 'desc' else False

    if sort_by not in valid_fields:
        raise HTTPException(400, detail= f"Invalid input. Select from {valid_fields}")

    if order not in ['asc', 'desc']:
        raise HTTPException(400, detail="Invalid input. Select from (asc, desc)")

    data = load_data()
    sorted_data = sorted(
        data.values(),
        key= lambda x:x.get(sort_by, 0),
        reverse= sort_order
    )

    return sorted_data



# C.R.U.D   --->    Create APIs

@app.post("/create")
def create_patient(patient_info: Patient):

    # load existing data
    data = load_data()

    # check if patient already exists
    if patient_info.id in data:
        raise HTTPException(status_code= 400, detail="Patient already exists")

    # add new patient to DB
    data[patient_info.id] = patient_info.model_dump(exclude={'id'})

    # save data in db
    save_data(data)

    # confirmation
    return JSONResponse(
        status_code=201, 
        content={'message':'patient created successfully!'}
        )


# C.R.U.D   --->    Update APIs

@app.put('/edit/{patient_id}')
def update_patient(patient_id: str, patient_update: PatientUpdate):

    # data from DB
    data = load_data()

    # check if patient exists or not
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient not found')

    # needed patient data, existing_patient_info -> will be (dict), without ID
    existing_patient_info = data[patient_id]

    # new data update received
    updated_patient_info = patient_update.model_dump(exclude_unset=True)
    # patient_update -> its a pydantic object of PatientUpdate class type
    # we used Optional + default in class -> so it doesn't raise error, to replace empty fields from client
    # .model_dump() -> to convert pydantic object to python dictionary
    # exclude_unset=True -> to remove default values of (empty fields from client)
    # Now store this filtered dictionary into -> updated_patient_info


    # picking key, value one by one from updated_patient_info and inserting in existing_patient_info
    for k,v in updated_patient_info.items():
        existing_patient_info[k] = v

    # now existing_patient_info (dict) -> pydantic object -> to initialize bmi and verdict
    # adding patient ID to existing_patient_info
    existing_patient_info['id'] = patient_id

    patient_pydantic_object = Patient(**existing_patient_info)
    # now patient_pydantic_object also contains - bmi and verdict
    
    # pydantic object -> dict
    existing_patient_info = patient_pydantic_object.model_dump(exclude={'id'})
    # exclude={'id'} - cause id is already in data , we need to replace the value for that id (nested dictionary)

    data[patient_id] = existing_patient_info

    # save data
    save_data(data)

    return JSONResponse(status_code=200, content={'message':'Patient Updated'})



# UPDATE flow

# 1. Load existing patient data.
# 2. Get the existing patient's dictionary.
# 3. Convert the incoming PatientUpdate object into a dictionary using exclude_unset=True.
# 4. Merge the updated fields into the existing dictionary.
# 5. Add the patient's ID using the string key "id".
# 6. Convert the dictionary into a Patient Pydantic object.
# 7. Serialize it back into a dictionary and save it.



# C.R.U.D   --->    Delete APIs

@app.delete('/delete/{patient_id}')
def delete_patient(patient_id: str):

    # load data
    data = load_data()

    # check if patient exists
    if patient_id not in data:
        raise HTTPException(status_code=404, detail='Patient does not exist')

    removed_data = data.pop(patient_id)
    save_data(data)

    return JSONResponse(status_code=200, content={
        'message': f'Patient {patient_id} deleted successfully',
        'deleted_info': removed_data
    })
    

    