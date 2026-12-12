const zmq = require("zeromq");

const socket = new zmq.Subscriber();

async function runSubscriber() {
  await socket.connect("tcp://127.0.0.1:9001");

  const channelName = process.argv[2] || "abra";
  socket.subscribe(channelName);
  console.log(`${channelName} ekibine abone olundu.`);

  for await (const [topic, msg] of socket) {
    console.log(`Topic: ${topic.toString()} | Mesaj: ${msg.toString()}`);
  }
}

runSubscriber();