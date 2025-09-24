from app.controllers.servise_controller import get_all_services, create_service, delete_service
from app.db.database import init_db
init_db() 

print(get_all_services())