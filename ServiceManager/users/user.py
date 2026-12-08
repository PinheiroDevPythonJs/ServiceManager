from pathlib import Path
from ServiceManager.service.service import Service
import json
import uuid

class User:
    def __init__(self, name, email, password, whatsapp = None, status = 'logged_in'):
        self.id = uuid.uuid4()
        self.name = name
        self.email = email
        self.password = password
        self.whatsapp =whatsapp or ''
        self.path_user = Path.cwd()/'users'/f'user{self.id}.json'
        self.path_user.parent.mkdir(exist_ok=True, parents=True)
        if not self.path_user.exists():
            self.path_user.write_text('[]', encoding='utf8')
        self.status = status
        self.services: list[Service] = []
        
        
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'name': self.name,
            'email': self.email,
            'password': self.password,
            'whatsapp': self.whatsapp,
            'status': self.status,
            'services': self.services
        }
    
    @classmethod
    def from_dict(cls, dados: dict):
        return cls(
            dados[id],
            dados['name'],
            dados['email'],
            dados['password'],
            dados['whatasapp'],
            dados['status'],
            dados['services']
        )
        
    
    def save_user(self):
        user = self.to_dict()
        with open(self.path_user, 'w', encoding='utf-8') as file:
            json.dump(user, file, indent=4, ensure_ascii=False)
        return user
         
         