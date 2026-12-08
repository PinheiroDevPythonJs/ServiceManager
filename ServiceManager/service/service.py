from datetime import datetime
import uuid


class Service:
    
    def __init__(self, name, description, category, creation_date: datetime = None, date: datetime = None, client=None):
        self.id = str(uuid.uuid4())
        self.name = name
        self.description = description
        self.category = category
        self.creation_date = creation_date or datetime.now()
        self.date = date or datetime.now()
        self.client = client
        
        
      
    def to_dict(self) -> dict:
        return {
            'id': self.id,
            'name': self.name,
            'description': self.description,
            'category': self.category,
            'creation_date': self.creation_date.isoformat(),
            'date': self.date,
            'client': self.client
        }
        
        
    @classmethod
    def from_dict(cls, dados: dict):
        return cls(
            dados['id'],
            dados['name'],
            dados['description'],
            dados['category'],
            dados['creation_date'],
            dados['date'],
            dados['client']
        )
        
  
    def __str__(self):
        return f"""
            ID: {self.id}
            Name: {self.name} 
            Description: {self.description} 
            Category: {self.category} 
            Data do Serviço: {self.date}
            Client: {self.client}
            Criado em: {self.creation_date}
        """
