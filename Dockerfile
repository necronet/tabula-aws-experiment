FROM public.ecr.aws/lambda/python:3.11

# Install Java
RUN yum install -y java-11-amazon-corretto-headless

# Install Python dependencies
COPY requirements.txt .
RUN pip install -r requirements.txt

# Copy function code
COPY app.py ${LAMBDA_TASK_ROOT}

CMD ["app.handler"]

