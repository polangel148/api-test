# тестовый проект
### Запустить командой   
```
uv run granian --interface asgi --host 0.0.0.0 --port 3000 --workers 14 --no-access-log --loop uvloop main:app  
```  
### Тестить утилитой **wrk**  
```
wrk -t 8 -c 100 -d 5s http://0.0.0.0:3000  
```
### Проверять что отдает через curl  
``` 
curl http://0.0.0.0:3000 | jq
```