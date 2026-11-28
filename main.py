from fastapi import FastAPI, Body
from contents import menu
from typing import Optional
from conf import cors

            
app = FastAPI()

cors.set_up(app)


@app.get("/")
async def root():
    return {"message": "Cafe APIへようこそ"}

@app.get("/menus")
async def get_menus(max_price : Optional[int] = None,category : Optional[str] = None):
    
    menus = menu.get_allmenus()
    filtered_menu=[]
    for me in menus:
        #カテゴリが指定されていて、かつ一致しない場合はスキップ
        if category is not None and category != me.category:
            continue
        
        #金額が指定されていてかつ、金額より高いメニューはスキップ
        if max_price is not None and max_price < me.price:
            continue

        else:
            filtered_menu.append(me)
        
    return filtered_menu
    
    return menu.get_allmenus()


@app.get("/menus/{menu_id}")
async def get_target_menu(menu_id: int):
    return menu.get_target_menu(menu_id)


@app.post("/menus")
async def create(new_menu_info = Body(
    { "id": 0, "name": "", "category": "", "price": 0, "description": "", "image": "" }
)):
    return menu.create(new_menu_info)

@app.put("/menus/{id}")
async def update(id: int,menu_update = Body(
    { "id": 0, "name": "", "category": "", "price": 0, "description": "", "image": "" }
)):
    return menu.update(id,menu_update)

@app.delete("/menus/{id}")
async def delete(id: int):
    return menu.delete(id)