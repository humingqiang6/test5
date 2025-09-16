import { useState, useEffect } from 'react';

/**
 * Custom hook for managing a counter with persistence in localStorage.
 * @param {string} key - The localStorage key to persist the counter value.
 * @param {number} initialValue - The initial value for the counter.
 * @returns {[number, Function, Function]} - An array containing the current count, increment function, and reset function.
 */
const usePersistentCounter = (key, initialValue = 0) => {
  const [count, setCount] = useState(() => {
    const savedCount = localStorage.getItem(key);
    return savedCount !== null ? parseInt(savedCount, 10) : initialValue;
  });

  useEffect(() => {
    localStorage.setItem(key, count.toString());
  }, [key, count]);

  const increment = () => setCount(count + 1);
  const reset = () => setCount(initialValue);

  return [count, increment, reset];
};

export default usePersistentCounter;