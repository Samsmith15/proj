from pydantic import BaseModel 


class product( BaseModel ):
    id : int 
    name : str 
    discription : str 
    price : float 
    quantity : int 
    
     