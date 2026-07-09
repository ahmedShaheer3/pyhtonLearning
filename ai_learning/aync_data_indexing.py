#Problem Statement:
# You are building a system that allows users to upload documents and then search for information in those documents.
# but this should not be syncronous beacsue there would be thoussand of docuemnts and it would take a lot of time to index all of them.
# also we need to index the documents in a way that is efficient and scalable. also when retirval time comes we need to retrive the documents fastly.
# for that we used the quueu and fast api server
# we are using valkey docker and prodcuar and consumer pattern to index the documents

from redis import Redis
from rq import Queue
# creating a client to connect to the valkey docker


queue_client = Queue(connection=Redis(host='localhost', port="6379"))

