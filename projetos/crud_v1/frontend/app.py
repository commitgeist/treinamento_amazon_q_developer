import os
import requests
import streamlit as st

API_URL = os.getenv("API_URL", "http://localhost:8003/api")

st.set_page_config(page_title="CRUD V1 Frontend", page_icon="🧩", layout="centered")
st.title("CRUD V1 - Streamlit")
st.caption(f"Consumindo API em: {API_URL}")


def list_items():
    r = requests.get(f"{API_URL}/items")
    r.raise_for_status()
    return r.json()


def create_item(data):
    r = requests.post(f"{API_URL}/items", json=data)
    r.raise_for_status()
    return r.json()


def update_item(item_id, data):
    r = requests.put(f"{API_URL}/items/{item_id}", json=data)
    r.raise_for_status()
    return r.json()


def delete_item(item_id):
    r = requests.delete(f"{API_URL}/items/{item_id}")
    if r.status_code not in (200, 204):
        r.raise_for_status()


with st.sidebar:
    st.header("Novo Item")
    name = st.text_input("Nome")
    description = st.text_area("Descrição")
    price = st.number_input("Preço", min_value=0.0, step=0.5)
    in_stock = st.checkbox("Em estoque", value=True)
    if st.button("Criar"):
        if not name:
            st.error("Nome é obrigatório")
        else:
            try:
                item = create_item(
                    {
                        "name": name,
                        "description": description or None,
                        "price": float(price),
                        "in_stock": in_stock,
                    }
                )
                st.success(f"Criado: {item['name']}")
                st.rerun()
            except Exception as e:
                st.error(str(e))


st.subheader("Itens")
try:
    items = list_items()
except Exception as e:
    st.error(f"Falha ao carregar itens: {e}")
    items = []

for item in items:
    with st.expander(f"{item['name']} - R$ {item['price']}"):
        st.write(item)
        c1, c2, c3 = st.columns(3)
        with c1:
            new_name = st.text_input("Nome", value=item["name"], key=f"n_{item['id']}")
        with c2:
            new_price = st.number_input(
                "Preço", value=float(item["price"]), key=f"p_{item['id']}", min_value=0.0, step=0.5
            )
        with c3:
            new_in_stock = st.checkbox("Em estoque", value=item["in_stock"], key=f"s_{item['id']}")
        new_description = st.text_area(
            "Descrição", value=item.get("description") or "", key=f"d_{item['id']}"
        )
        cc1, cc2 = st.columns(2)
        if cc1.button("Salvar", key=f"u_{item['id']}"):
            try:
                update_item(
                    item["id"],
                    {
                        "name": new_name,
                        "description": new_description or None,
                        "price": float(new_price),
                        "in_stock": bool(new_in_stock),
                    },
                )
                st.success("Atualizado")
                st.rerun()
            except Exception as e:
                st.error(str(e))
        if cc2.button("Excluir", key=f"del_{item['id']}"):
            try:
                delete_item(item["id"])
                st.warning("Excluído")
                st.rerun()
            except Exception as e:
                st.error(str(e))
