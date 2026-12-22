FROM python:3.12
WORKDIR /code
ADD requirements.txt requirements.txt
RUN pip install -r requirements.txt
COPY app.py app.py
COPY static static
CMD ["python", "-u", "app.py"]
