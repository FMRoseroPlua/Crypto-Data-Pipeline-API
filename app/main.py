
import requests

def get_crypto_data(crypto_symbol):
    url = f"https://api.coingecko.com/api/v3/coins/{crypto_symbol}"
    response = requests.get(url)
    if response.status_code == 200:
        return response.json()
    else:
        return None

# print(get_crypto_data("bitcoin"))

import pandas as pd
def transform_crypto_data(data):
    if data:
        df = pd.DataFrame([data])
        return df["market_data"][["current_price", "market_cap", "total_volume"]]
        # df = df[['id', 'symbol', 'name', 'market_data.current_price.usd', 'market_data.market_cap.usd', 'market_data.total_volume.usd']]
        # df.rename(columns={
        #     'market_data.current_price.usd': 'current_price_usd',
        #     'market_data.market_cap.usd': 'market_cap_usd',
        #     'market_data.total_volume.usd': 'total_volume_usd'
        # }, inplace=True)
        # return df
    else:
        return None

print(transform_crypto_data(get_crypto_data("ripio")))

#docker compose up -d      # crea y arranca el contenedor en segundo plano
#docker compose ps         # comprueba que está "running"
#docker compose logs db    # ver qué está pasando si algo falla
#docker compose down       # apaga y elimina el contenedor (tus datos se conservan)
#docker compose down -v    # lo mismo pero BORRA también los datos
#docker compose ps         # Ver contenedores
#docker compose restart    # Reinicia el contenedor.

# docker stop crypto_db Detiene el contenedor.
# docker start crypto_db Vuelve a iniciarlo.
# docker rm crypto_db Elimina el contenedor, pero no el volumen.
# docker compose down Elimina los contenedores, conserva los volúmenes nombrados.
# docker compose down -v Elimina también los volúmenes declarados.

#Desde Python, la conexión (la usaremos con SQLAlchemy más adelante) tendrá esta forma:
#postgresql+psycopg2://crypto_user:tu_contraseña@localhost:5432/crypto_db