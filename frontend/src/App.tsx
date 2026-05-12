import { BackendUtcTime } from "./components/BackendUtcTime";
import { LocalClock } from "./components/LocalClock";

import "./App.css";

export default function App() {
  return (
    <div className="app">
      <h1 className="title">Time dashboard</h1>
      <LocalClock />
      <BackendUtcTime />
    </div>
  );
}
