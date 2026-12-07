import gradio as gr
import json
import os

DATA_FILE = "sample_data.json"

# Create the sample data file automatically.
if not os.path.exists(DATA_FILE):
    sample_data = {
        "PET001": {
            "owner_name": "Aisha",
            "pet_name": "Buddy",
            "pet_type": "Dog",
            "breed": "Labrador",
            "age": 3,
            "care_type": "Vaccination",
            "care_date": "2026-12-01",
            "care_details": "Annual vaccination"
        }
    }
    with open(DATA_FILE, "w") as file:
        json.dump(sample_data, file, indent=4)


def load_data():
    with open(DATA_FILE, "r") as file:
        return json.load(file)


def save_pet(pet_id, owner_name, pet_name, pet_type, breed, age, care_type, care_date, care_details):
    if not pet_id or not owner_name or not pet_name:
        return "Please enter Pet ID, owner name and pet name."

    data = load_data()
    data[pet_id] = {
        "owner_name": owner_name,
        "pet_name": pet_name,
        "pet_type": pet_type,
        "breed": breed,
        "age": age,
        "care_type": care_type,
        "care_date": care_date,
        "care_details": care_details
    }

    with open(DATA_FILE, "w") as file:
        json.dump(data, file, indent=4)

    return "Record saved successfully."


def retrieve_pet(pet_id):
    data = load_data()

    if pet_id in data:
        pet = data[pet_id]
        return (
            f"Pet ID: {pet_id}\n"
            f"Owner Name: {pet['owner_name']}\n"
            f"Pet Name: {pet['pet_name']}\n"
            f"Pet Type: {pet['pet_type']}\n"
            f"Breed: {pet['breed']}\n"
            f"Age: {pet['age']}\n"
            f"Care Type: {pet['care_type']}\n"
            f"Care Date: {pet['care_date']}\n"
            f"Care Details: {pet['care_details']}"
        )

    return "No record found for this Pet ID."


with gr.Blocks() as app:
    gr.Markdown("# PetCare Management System")
    gr.Markdown("Enter a pet's details, save the record, and retrieve it using the Pet ID.")

    with gr.Tab("Enter and Save Record"):
        pet_id = gr.Textbox(label="Pet ID")
        owner_name = gr.Textbox(label="Owner Name")
        pet_name = gr.Textbox(label="Pet Name")
        pet_type = gr.Dropdown(["Dog", "Cat", "Bird", "Other"], label="Pet Type")
        breed = gr.Textbox(label="Breed")
        age = gr.Number(label="Age", precision=0)
        care_type = gr.Dropdown(["Appointment", "Vaccination"], label="Care Record Type")
        care_date = gr.Textbox(label="Care Date (YYYY-MM-DD)")
        care_details = gr.Textbox(label="Care Details")
        save_button = gr.Button("Save Record")
        save_message = gr.Textbox(label="Status", interactive=False)
        save_button.click(
            save_pet,
            inputs=[pet_id, owner_name, pet_name, pet_type, breed, age, care_type, care_date, care_details],
            outputs=save_message
        )

    with gr.Tab("Retrieve Saved Record"):
        search_pet_id = gr.Textbox(label="Enter Pet ID")
        retrieve_button = gr.Button("Retrieve Record")
        retrieved_record = gr.Textbox(label="Saved Pet Record", lines=10, interactive=False)
        retrieve_button.click(retrieve_pet, inputs=search_pet_id, outputs=retrieved_record)

print("App and sample_data.json are ready.")
print("Sample record available: PET001 (Buddy)")
