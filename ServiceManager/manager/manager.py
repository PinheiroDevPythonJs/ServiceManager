from pathlib import Path
import json
from ServiceManager.service.service import Service
from ServiceManager.users.user import User

class ServiceManager():
    categories = [
        'Montagem de  Móveis',
        'Instalação de Ar Condicionado',
        'Manutenção Elétrica',
        'Manutenção Hidrálica',
        'Pedreiro Alvenaria',
        'Pintura Residencial',
        'Manutenção Mecãnica de Autos',
        'Manutenção Mecãnica Industrial',
        'Marido de Aluguel',
        'Garota de Programa'
    ]
    
    service: Service = None
    
    @classmethod
    def _save_all(cls, services):
        path_services = Path.cwd()/'services.json'
        with open(path_services, 'w', encoding='utf-8') as file:
            json.dump(services, file, indent=4, ensure_ascii=False)
        
    
    @classmethod
    def save_service(cls):
        services = cls.get_services()
        services.append(cls.service.to_dict())
        cls._save_all(services)
        
            
    @classmethod
    def get_services(cls):
        path_services = Path.cwd()/'services.json'
        path_services.parent.mkdir(parents=True, exist_ok=True)
        try:
            if not path_services.exists():
                path_services.write_text('[]', encoding='utf-8')
            with open(path_services, 'r', encoding='utf-8') as file:
                services = json.load(file) 
            return services
        except Exception as error:
            print(f'Erro ao Acessar o services.json: {error}')
            path_services.write_text('[]', encoding='utf-8')
                
    
    @classmethod
    def edit_service(cls, indice, **kwargs):
        print(kwargs)
        services = cls.get_services()
        service = services[indice]
        for key, value in kwargs.items():
            if key in service and value is not None:
                service[key] = value
        cls._save_all(services)
        return services
    
        
    @classmethod
    def get_service(cls, service):
        services = cls.get_services()
        cls.service = [servico for servico in services if servico == service][0]
        return cls.service 
    
    
    @classmethod
    def delete_service(cls, indice):
        services = cls.get_services()
        print('Índice:', indice)
        services.pop(int(indice))
        cls._save_all(services)
        return services
            
