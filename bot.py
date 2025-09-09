from minecraft.networking.connection import Connection
from minecraft.networking.packets import Packet, clientbound, serverbound

# Configuración del bot
USERNAME = "H2N_DEV"         # Nombre de usuario offline
SERVER_IP = "lexusmc.sdlf.fun"
SERVER_PORT = 30869          # Cámbialo si es necesario
VERSION = "1.19.3"           # Versión del servidor (solo referencia)

# Crear conexión
connection = Connection(SERVER_IP, SERVER_PORT, auth_token={"username": USERNAME})

# Evento: cuando se conecta
def handle_join_game(join_game_packet):
    print(f"✅ Bot {USERNAME} conectado a {SERVER_IP}:{SERVER_PORT}")

# Evento: cuando llega un mensaje de chat
def handle_chat_message(packet):
    try:
        print(f"💬 Chat: {packet.json_data}")
    except:
        pass

# Evento: cuando se desconecta
def handle_disconnect(packet):
    print(f"⚠️ Desconectado: {packet.json_data}")

# Vincular eventos
connection.register_packet_listener(handle_join_game, clientbound.play.JoinGamePacket)
connection.register_packet_listener(handle_chat_message, clientbound.play.ChatMessagePacket)
connection.register_packet_listener(handle_disconnect, clientbound.login.LoginDisconnectPacket)
connection.register_packet_listener(handle_disconnect, clientbound.play.DisconnectPacket)

# Conectar al servidor
print(f"🔄 Conectando a {SERVER_IP}:{SERVER_PORT} como {USERNAME} (offline)...")
connection.connect()
