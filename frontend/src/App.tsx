import { BackendUtcTime } from "./components/BackendUtcTime";
import { LocalClock } from "./components/LocalClock";
import { StringReverser } from "./components/StringReverser";
import { WorldClock } from "./components/WorldClock";

import "./App.css";

export default function App() {
  return (
    <div className="app">
      <h1 className="title">Time dashboard</h1>
      <LocalClock />
      <BackendUtcTime />
      <WorldClock />
      <StringReverser />
    </div>
  );
}
