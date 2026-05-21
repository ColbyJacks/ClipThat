import speech_recognition as sr

print("--- Your Available Microphones ---")
for index, name in enumerate(sr.Microphone.list_microphone_names()):
    print(f'Device {index}: "{name}"')
print("------------------------------------")