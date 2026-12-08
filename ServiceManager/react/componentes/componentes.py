from reactpy import component, html, use_state, event
from ServiceManager.service.service import Service
from ServiceManager.manager.manager import ServiceManager
from ServiceManager.users.user import User
from datetime import datetime

className = 'className'


@component
def FormUser(
    user, 
    set_user,
):
    
    name, set_name = use_state('')
    email, set_email = use_state('')
    password, set_password = use_state('')
    whatsapp, set_whatsapp = use_state('')
    
    @event(prevent_default=True)
    def create_user(event):
        ServiceManager.user = User(
            name=name,
            email=email,
            password=password,
            whatsapp=whatsapp
        )
        set_user(ServiceManager.user.save_user())
        
    
    return html.form(
        {'on_submit': create_user, className: 'flex flex-col items-center gap-2 w-full m-2 p-2'},
        html.div(
            {},
            html.label('Name'),
            html.input({'value': name, 'on_change': lambda event: set_name(event['target']['value']), className: 'border-1 field-sizing-content min-w-32 max-w-full'})
        ),
        html.div(
            {},
            html.label('Email'),
            html.input({'value': email, 'on_change': lambda event: set_email(event['target']['value']), 'type': 'email', 'required': True, className: 'border-1 field-sizing-content min-w-32 max-w-full'})
        ),
        html.div(
            {},
            html.label('PassWord'),
            html.input({'value': password, 'on_change': lambda event: set_password(event['target']['value']), 'type': 'password', 'required': True, className: 'border-1 field-sizing-content min-w-32 max-w-full'})
        ),
        html.div(
            {},
            html.label('Whatsapp'),
            html.input({'value': whatsapp, 'on_change': lambda event: set_whatsapp(event['target']['value']), 'type': 'tel', 'required': True, className: 'border-1 field-sizing-content min-w-32 max-w-full'})
        ),
        html.button({'type': 'submit', className: 'bg-blue-700 text-white rounded-md cursor-pointer p-2 mt-4'}, 'Criar Conta')
    )


@component
def FormService(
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
    set_date,
):
    
    
    @event(prevent_default=True)    
    def post_service(event_data):
        if editing:
            service = services[indice]
            ServiceManager.edit_service(indice, name=name, description=description, category=category, date=date)
            set_services(ServiceManager.get_services())
            set_name('')
            set_description('')
            set_category('')
            set_date('')
            set_duplicate(False)
            set_editing(False)
        else:
            if name.strip():
                ServiceManager.service = Service(name=' '.join(name.split()), description=description, category=category, date=date)
                ServiceManager.save_service()
                set_services(ServiceManager.get_services())
                set_name('')
                set_description('')
                set_category('')
                set_date('')
                set_duplicate(False)
                
        
        
    return html.form(
        {'on_submit': post_service, className: 'flex flex-col items-center gap-2 p-2'},
        html.h2({className: 'text-4xl text-purple-800 m-2'}, 'Preencha o Service'),
        html.div(
            {className: 'flex gap-2'},
           html.label('Service Title: '),
           html.input({'value': name, 'on_change': lambda event: set_name(event['target']['value']), className: 'border-1 field-sizing-content min-w-32 max-w-full'}) 
        ),
        html.div(
            {className: 'flex gap-2 w-full'},
            html.label({className: 'm-4'},'Description Service: '),
            html.textarea({'value': description, 'on_change': lambda event: set_description(event['target']['value']), className: 'border-1 field-sizing-content min-w-32 max-w-full'})
        ),
        html.select(
            {'value': category, 'on_change': lambda event: set_category(event['target']['value'])},
            html.option({'value': ''}, 'Escolha uma Categoria'),
            [html.option({'value': category}, category) for category in ServiceManager.categories]
        ),
        html.div(
            {className: 'flex gap-2'},
            html.label('Escolha uma Data -> '),
            html.input({'value': date, 'on_change': lambda event: set_date(event['target']['value']), 'type': 'date', className: 'border-1 field-sizing-content min-w-32 max-w-full'})
        ),
        html.button({'type': 'submit', className: 'bg-blue-700 text-white rounded-md cursor-pointer p-2 mt-4'}, 'Add Service'),
        html.p({className: 'text-red-400'}, 'Service Duplicate') if duplicate else None
    )


@component
def ServiceCard(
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
):
    
    def handle_delete(service):
        i = services.index(service)
        set_indice(i)
        ServiceManager.delete_service(i)
        set_services(ServiceManager.get_services())

    
    def handle_edit(service):
        set_duplicate(False)
        set_name(service.get('name'))
        set_description(service.get('description'))
        set_category(service.get('category'))
        set_date(service.get('date'))
        i = services.index(service)
        set_indice(i)
        set_editing(True)
        
    
    return html.section(
        {className: 'flex gap-4 justify-center flex-wrap'},
        [
            html.div(
                {className: 'W-full max-w-full flex flex-col gap-2 items-center bg-purple-400 rounded-md p-2'},
                html.h3(service.get('name')),
                html.div(
                    {className: 'flex gap-2'},
                    html.span('Category -> '),
                    html.p(service.get('category'))
                ),
                html.div(
                    {className: 'flex flex-col gap-2 items-center'},
                    html.span('Description: '),
                    html.p(service.get('description'))
                ),
                html.div(
                    {className: 'flex gap-2'},
                    html.span('Data de Realizar o Service: '),
                    html.p(service.get('date'))
                ),
                html.div(
                    {className: 'flex gap-4'}, 
                    html.button({'on_click': lambda event, s=service: handle_edit(service=s), className: 'bg-blue-700 text-white p-2 rounded-md cursor-pointer'}, 'Editar'), 
                    html.button({'on_click': lambda event, s=service: handle_delete(service=s), className: 'bg-red-700 text-white p-2 rounded-md cursor-pointer'}, 'Excluir')
                    )
            ) for service in services
        ] if services else None
    )
  