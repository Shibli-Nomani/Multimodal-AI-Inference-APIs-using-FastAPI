# 🤖 Assignment: Multimodal AI Inference APIs (RESTful APIs) using FastAPI

This API performs multiple AI tasks:  
- 🗣 **Speech to Text (STT)**  
- 🔊 **Text to Speech (TTS)**  
- 🎨 **Text to Image Generation**  


## 📚 About FastAPI  and Restful API

- FastAPI Application → A web application built using the FastAPI framework that allows you to create and run APIs quickly and efficiently. It’s easy to use, supports asynchronous operations, and auto-generates interactive documentation (Swagger UI & ReDoc).

- RESTful APIs → A type of web service that follows the REST (Representational State Transfer) principles, where data is accessed and manipulated using standard HTTP methods like GET, POST, PUT, and DELETE.

---

## 🗺 System Flow Diagram  

```mermaid
flowchart LR
    A[🧑 User Input] --> B[🌐 FastAPI Endpoint]
    B --> C{🔍 AI Processing}
    C -->|🗣 Speech to Text| D[📝 Transcribed Text]
    C -->|🔊 Text to Speech| E[🎵 Audio Output]
    C -->|🎨 Text to Image| F[🖼 Generated Image]
    D --> G[📤 API Response]
    E --> G
    F --> G
    G --> H[✅ Final Output to User]

```
## 🔍 Project Structure

![alt text](image-14.png)


## 🛠 Create Project Folder in powershell terminal
- create directory
```sh
mkdir Multimodal AI Inference APIs using FastAPI
```
## 🐍 Create Virtual Environment for Python in powershell terminal, wsl, Docker Setup

- Make sure wsl is working properly in windows system

**💡 To learn more:**  https://github.com/Shibli-Nomani/AI-Agent-Retrieve-Data-From-MongoDB

```sh
pyenv shell 3.10.8
```
```sh
python -m venv env
```
```sh
.\env\Scripts\activate
```
### Create Files and directory in WSL (Ubuntu 20.4) Terminal uder `Multimodal AI Inference APIs using FastAPI `directory

```sh
mkdir app
touch requirements.txt
touch README.md
```

### Create Files and directories under app in wsl (Ubuntu 20.4) Terminal
```sh
cd app
touch main.py
mkdir routes
mkdir services
```

### Create Files under routes in wsl (Ubuntu 20.4) Terminal
```sh
cd routes
touch stt.py tts.py image_gen.py
```

### Create Files under services in wsl (Ubuntu 20.4) Terminal
- go back to previous directory
```sh
cd ..
```
```sh
cd services
```
```sh
touch sst_service.py tts_service.py image_service.py
```
## 💡 Learn about Fast API
* Link-1-Get Start with Fast API: https://www.youtube.com/watch?v=iWS9ogMPOI0&t=163s
* Link-2-Docker+FastAPI-Part-1: https://www.youtube.com/watch?v=CzAyaSolZjY&t=13s
* Link-3-Docker+FastAPI-Dev-Stag-production-Part-2: https://www.youtube.com/watch?v=8kOubC4sYNk
* Link-4-Docker+FastAPI-DockerRepo-CloudRunPart-3: https://www.youtube.com/watch?v=bcYmfHOrOPM

- **main.py:** `uvicorn.run("main:app", host="0.0.0.0", port=8002, reload=True)`
- **docker .yml file:** `command: uvicorn app.main:app --host 0.0.0.0 --port 8002 --reload`
- **DockerFile:** `CMD ["uvicorn", "app.main:app", "--host", "0.0.0.0", "--port", "8002"]`

- As we change the port details 8002. This is the way test the FastAPI is working properly or not. Apply on your browser.

`127.0.0.1:8002/doc`
`127.0.0.1:8002/redoc`

## 📜 Go back to project directory and install requirements.txt
add the list of required python libraries to be install

### Run .py file in powershell terminal at virtual 

python diretory\sub-dir\stt_service.py

### Run Fast API with changing port details -- (by default: 8000)
**declaration:**
<h5>main.py</h5>

```sh
if __name__ == "__main__":
    # Run the application with uvicorn
    uvicorn.run("main:app", host="0.0.0.0", port=8002, reload=True)
```

## 🧩 Fast API Local Host with doc to run your apps on browser 
http://127.0.0.1:8002/docs/

http://127.0.0.1:8002/redocs/


## 🐳 Prepare Docker Environment

- 📁 Create Dockerfile, docker-compose-multimodelAPI.yml, and .dockerignore

- 🐧 Use Ubuntu 20.04 + Python dependencies inside container

- ✅ Ensure Docker Desktop and Ubuntu 20.04 are running

- ⚡ .dockerignore excludes unnecessary files (e.g., logs, cache, venv) to keep builds clean and fast
- check wsl status
```sh
wsl -l -v
```
- Run following command to check docker version

```sh
docker version
```
- Build Docker Compose docker-compose-multimodelAPI.yml
```sh
docker compose -f docker-compose-multimodelAPI.yml up --build
```
![alt text](image-2.png)

## ⏹️ Update anything and Up the docker container without Build from Ubuntu Terminal(wsl)
⏹️ Stop Server & Manage Docker Containers  

- **Stop the FastAPI server**  

```sh
CTRL + C + Enter
```
- To STOP Container

```sh
docker compose -f docker-compose-multimodelAPI.yml down 
```

- Then up the docker again
```sh
docker compose -f docker-compose-multimodelAPI.yml up -d

```
- Then CURL it via terminal:
 
 ```sh
 curl http://127.0.0.1:8002/docs
 ```
- To see the logs
```sh
 docker compose -f docker-compose-multimodelAPI.yml logs
```
![alt text](image-10.png)

- For Conatiner details

```sh
Docker ps
```
![alt text](image.png)


## ▶️ FastAPI Deployed in Docker -- Output Result

```sh
http://127.0.0.1:8002/docs
```
![alt text](image-3.png)

## 🎤 1. Speech to Text in FastAPI
We use **AutoModelForSpeechSeq2Seq** with the **openai/whisper-tiny** model because it’s lightweight and fast, yet accurate for transcription.

![alt text](image-5.png)

- **👍 Output Response:**

![alt text](image-6.png)

## 🔊 2. Text to Speech  
Uses **FastAPItts_models/en/ljspeech/glow-tts** to convert text into clear, natural-sounding speech quickly and efficiently.
Let me know if you want it even shorter or more detailed!

![alt text](image-7.png)

- **👍 Output Response:**
![alt text](image-8.png)

## 🎨 3. Text to Image  

Uses a **Diffusion model** (AbyssOrangeMix3) for high-quality image generation, leveraging efficient **float16** precision to reduce memory and speed up inference.  

It employs negative prompts like `"bad-picture-chill-75v"`, `"badhandv4"`, and quality filters to prevent common issues such as low resolution, bad anatomy, and watermarks, ensuring cleaner and more realistic images.


![alt text](image-9.png)

- **👍 Output Response**

![alt text](image-12.png)

![alt text](image-13.png)



- To see the logs
```sh
 docker compose -f docker-compose-multimodelAPI.yml logs
```

![alt text](image-11.png)

## ❌ Add .gitigore before pushing to Github
add list of files and folders which are going to ignore while pushing to github.

## 🐙 Git Initiate, Git Push and Commit

```sh
git init
```
![alt text](image-15.png)

## 📝 Summary

| Item                          | Model Used                     | Description                                                                 | Purpose                                                                        | Most Important Code Line                                                                                           |
|-------------------------------|-------------------------------|-----------------------------------------------------------------------------|--------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------|
| 🎙️ Speech-to-Text (STT)        | openai/whisper-tiny           | Converts spoken language from audio to text, optimized for accuracy and speed. | Modular API endpoint `/stt/` for audio transcription enabling voice input.     | `stt_pipeline = pipeline("automatic-speech-recognition", model=model, tokenizer=processor.tokenizer, feature_extractor=processor.feature_extractor, torch_dtype=torch_dtype, device=device)` |
| 🗣️ Text-to-Speech (TTS)        | tts_models/en/ljspeech/glow-tts | Synthesizes natural speech from text, outputs `.wav` audio files.             | API endpoint `/tts/` for audio generation to let the app "speak" to users.     | `tts_model.tts_to_file(text=text, file_path=output_path)`                                                         |
| 🖼️ Image Generation            | AbyssOrangeMix3/AOM3_orangemixs | Generates images from text prompts via Stable Diffusion model.                | API endpoint `/image-gen/` for on-demand visual content generation.            | `image_pipeline = StableDiffusionPipeline.from_single_file(**pipeline_args); image_pipeline = image_pipeline.to(device)` |


## Authors

- [@LinkedIn Khan MD Shibli Nomani](https://www.linkedin.com/in/khan-md-shibli-nomani-45445612b/)