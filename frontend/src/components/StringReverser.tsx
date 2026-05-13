import { FormEvent, useState } from "react";

import { fetchReverseString } from "../services/stringApi";

export function StringReverser() {
  const [input, setInput] = useState("");
  const [original, setOriginal] = useState<string | null>(null);
  const [reversed, setReversed] = useState<string | null>(null);
  const [error, setError] = useState<string | null>(null);
  const [loading, setLoading] = useState(false);

  const handleSubmit = async (e: FormEvent<HTMLFormElement>) => {
    e.preventDefault();

    if (!input.trim()) {
      setError("Please enter a string to reverse");
      return;
    }

    setLoading(true);
    setError(null);

    try {
      const result = await fetchReverseString(input);
      setOriginal(result.original);
      setReversed(result.reversed);
    } catch (e) {
      setError(e instanceof Error ? e.message : "Failed to reverse string");
      setOriginal(null);
      setReversed(null);
    } finally {
      setLoading(false);
    }
  };

  return (
    <section className="panel" aria-label="String reverser">
      <h2>String Reverser</h2>
      <form onSubmit={handleSubmit} className="string-form">
        <input
          type="text"
          value={input}
          onChange={(e) => setInput(e.target.value)}
          placeholder="Enter a string to reverse"
          className="string-input"
          disabled={loading}
          aria-label="String input"
        />
        <button type="submit" className="submit-button" disabled={loading}>
          {loading ? "Reversing…" : "Reverse"}
        </button>
      </form>

      {error && <p className="status error">{error}</p>}

      {original !== null && reversed !== null && !error && (
        <div className="results">
          <div className="result-item">
            <p className="result-label">Original</p>
            <p className="result-value">{original}</p>
          </div>
          <div className="result-item">
            <p className="result-label">Reversed</p>
            <p className="result-value">{reversed}</p>
          </div>
        </div>
      )}
    </section>
  );
}