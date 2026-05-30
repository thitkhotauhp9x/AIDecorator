FROM python:3.14-alpine
RUN pip install poetry
RUN poetry config virtualenvs.in-project true
CMD ["python"]
