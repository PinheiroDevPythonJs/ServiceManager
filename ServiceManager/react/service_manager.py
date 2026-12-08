from reactpy import component, html, use_state, use_effect
from ServiceManager.react.componentes.componentes import FormService, ServiceCard, FormUser
from ServiceManager.service.service import Service
from ServiceManager.manager.manager import ServiceManager
from ServiceManager.users.user import User

@component
def AppServiceManager():
    user, set_user = use_state(None)
    services, set_services = use_state(ServiceManager.get_services)
    name, set_name = use_state('')
    description, set_description = use_state('')
    category, set_category = use_state('')
    date, set_date = use_state('')
    editing, set_editing = use_state(False)
    duplicate, set_duplicate = use_state(False)
    indice, set_indice = use_state(None)
    
    className = 'className'
    
    return(
        html.main(
            {className: 'min-h-screen flex flex-col items-center gap-2 p-2'},
            html.div(
                html.h1(
                    {className: 'text-blue-700 text-6xl'}, 
                    f"Bem Vindo ao Service Manager ", 
                    html.span(user.get('name')) if user else None
                )
            ),
            FormUser(user, set_user) if user is not None else None,
            FormService(
                name, 
                set_name, 
                services, 
                set_services, 
                editing, 
                set_editing, 
                duplicate, 
                set_duplicate, 
                indice, 
                set_indice,
                description,
                set_description,
                category,
                set_category,
                date,
                set_date
            ),
            ServiceCard(
                name, 
                set_name, 
                services, 
                set_services, 
                editing, 
                set_editing, 
                duplicate, 
                set_duplicate, 
                indice, 
                set_indice,
                description,
                set_description,
                category,
                set_category,
                date,
                set_date
            ) if services else None,
        )
    )
