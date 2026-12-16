/**
 * The first screen a load shows before the world list arrives: a deep link
 * holds on the quiet arriving state, never the launch screen's world cards.
 */
import { cleanup, fireEvent, render, screen, waitFor } from '@testing-library/react';
import { afterEach, beforeEach, describe, expect, it, vi } from 'vitest';
import App from './App';

const worldSummary = {
  world_key: 'don',
  census_id: 'donatism',
  display_name: 'Donatism',
  card_name: 'Donatist Africa',
  representative: { name: 'Fidelis' },
  time_window: { start: 311, end: 411 },
  place: 'Carthage',
  thinness_statement: '',
  doorway_description: null,
  horizon: null,
  living_tradition_flag: false,
  starters: [],
  app: { order: 1, accent_color: '#000', portrait: '/x.png' },
};

function json(body: unknown) {
  return Promise.resolve(new Response(JSON.stringify(body), { status: 200, headers: { 'Content-Type': 'application/json' } }));
}

let releaseWorlds: () => void;

beforeEach(() => {
  sessionStorage.clear();
  const worldsGate = new Promise<void>((resolve) => {
    releaseWorlds = resolve;
  });
  vi.stubGlobal(
    'fetch',
    vi.fn((url: string) => {
      if (url.endsWith('/api/worlds')) return worldsGate.then(() => json({ worlds: [worldSummary] }));
      if (url.endsWith('/api/session')) return new Promise(() => {});
      return json({});
    }),
  );
});

afterEach(() => {
  vi.unstubAllGlobals();
  window.history.replaceState({}, '', '/');
});

describe('first screen', () => {
  it('holds on the arriving state, not the world cards, while a deep link waits for the world list', async () => {
    window.history.replaceState({}, '', '/?worlds=donatism&mode=interview');
    const { container } = render(<App />);

    expect(screen.getByRole('status')).toHaveTextContent('Opening the conversation');
    expect(container.querySelector('.launch')).toBeNull();

    releaseWorlds();
    await waitFor(() => expect(container.querySelector('.conv-card')).not.toBeNull());
    expect(container.querySelector('.launch')).toBeNull();
  });

  it('puts a question carried in as #q= in the message box, unsent, and drops it from the address', async () => {
    window.history.replaceState({}, '', `/?worlds=donatism&mode=interview#q=${encodeURIComponent("What did you make of the Traditores' bishops?")}`);
    const { container } = render(<App />);
    expect(window.location.hash).toBe('');
    expect(window.location.search).toBe('?worlds=donatism&mode=interview');

    releaseWorlds();
    await waitFor(() => expect(container.querySelector('.conv-card')).not.toBeNull());
    const box = container.querySelector('.composer-row textarea') as HTMLTextAreaElement;
    expect(box.value).toBe("What did you make of the Traditores' bishops?");
    expect(container.querySelector('.turn--participant')).toBeNull();
  });

  it('falls back to the launch screen when the deep link names no known world', async () => {
    window.history.replaceState({}, '', '/?worlds=nowhere&mode=interview');
    const { container } = render(<App />);
    expect(container.querySelector('.launch')).toBeNull();

    releaseWorlds();
    await waitFor(() => expect(container.querySelector('.launch')).not.toBeNull());
    expect(screen.getByRole('alert')).toHaveTextContent("We couldn't find that Christian tradition here");
  });

  it('opens on the launch screen when there is no deep link and nothing to resume', () => {
    const { container } = render(<App />);
    expect(container.querySelector('.launch')).not.toBeNull();
  });
});

describe('when the session cannot start', () => {
  afterEach(cleanup);

  it('shows the failure on the launch screen with a Try again that starts the same conversation', async () => {
    let sessionCalls = 0;
    vi.stubGlobal(
      'fetch',
      vi.fn((url: string) => {
        if (url.endsWith('/api/worlds')) return json({ worlds: [worldSummary] });
        if (url.endsWith('/api/session')) {
          sessionCalls += 1;
          return Promise.resolve(new Response(JSON.stringify({ detail: 'busy' }), { status: 503, headers: { 'Content-Type': 'application/json' } }));
        }
        return json({});
      }),
    );
    render(<App />);
    fireEvent.click(await screen.findByRole('button', { name: /Begin the Interview/ }));
    const alert = await screen.findByRole('alert');
    expect(alert).toHaveTextContent('try again in a moment');
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    await waitFor(() => expect(sessionCalls).toBe(2));
  });

  it('offers Try again when the world list cannot be loaded, and loads it again', async () => {
    let listCalls = 0;
    vi.stubGlobal(
      'fetch',
      vi.fn((url: string) => {
        if (url.endsWith('/api/worlds')) {
          listCalls += 1;
          return listCalls === 1 ? Promise.resolve(new Response('{}', { status: 503 })) : json({ worlds: [worldSummary] });
        }
        return json({});
      }),
    );
    render(<App />);
    fireEvent.click(await screen.findByRole('button', { name: 'Try again' }));
    expect(await screen.findByRole('button', { name: /Begin the Interview/ })).toBeTruthy();
  });

  it('offers Try again after a network failure at session start', async () => {
    vi.stubGlobal(
      'fetch',
      vi.fn((url: string) => {
        if (url.endsWith('/api/worlds')) return json({ worlds: [worldSummary] });
        if (url.endsWith('/api/session')) return Promise.reject(new TypeError('Failed to fetch'));
        return json({});
      }),
    );
    render(<App />);
    fireEvent.click(await screen.findByRole('button', { name: /Begin the Interview/ }));
    expect(await screen.findByRole('button', { name: 'Try again' })).toBeTruthy();
  });
});
