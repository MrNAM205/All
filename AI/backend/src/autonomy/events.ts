// src/autonomy/events.ts

let eventBuffer: any[] = [];

/**
 * Push a new event into the buffer.
 */
export function pushEvent(event: any) {
  eventBuffer.push({
    ...event,
    timestamp: Date.now()
  });
}

/**
 * Drain all events and clear the buffer.
 */
export function drainEvents() {
  const copy = [...eventBuffer];
  eventBuffer = [];
  return copy;
}

/**
 * Peek at events without clearing.
 */
export function peekEvents() {
  return [...eventBuffer];
}

