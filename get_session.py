from pyrogram import Client

api_id = 32754135
api_hash = "1c563df10e342e302ee842e5dc27c580"

print("--- جاري فتح الجلسة ---")
app = Client("my_session", api_id=api_id, api_hash=api_hash)
app.start()
print("كود الجلسة الخاص بك هو:")
print(app.export_session_string())
app.stop()