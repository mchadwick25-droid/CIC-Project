import { act, cleanup, fireEvent, render, screen } from '@testing-library/react';
import { afterEach, describe, expect, it, vi } from 'vitest';
import { Launch } from './Launch';

const props = {
  worlds: [],
  isLoading: false,
  error: null,
  seated: [],
  tableFocus: false,
  convening: false,
  tableError: null,
  onBeginInterview: () => {},
  onToggleSeat: () => {},
  onSeatPairing: () => {},
  onConvene: () => {},
};

describe('Launch feedback', () => {
  afterEach(() => {
    cleanup();
    vi.unstubAllGlobals();
  });

  it('offers "Tell us what you think" and posts the comment with page launch', async () => {
    const fetchMock = vi.fn().mockResolvedValue({ ok: true, status: 201, json: async () => ({ id: 'x' }) });
    vi.stubGlobal('fetch', fetchMock);
    const { container } = render(<Launch {...props} />);
    expect(container.querySelector('.launch__foot')).not.toBeNull();
    fireEvent.click(screen.getByRole('button', { name: 'Tell us what you think' }));
    fireEvent.change(screen.getByLabelText('What was this like for you? What should we do better?'), { target: { value: 'Clear.' } });
    await act(async () => {
      fireEvent.click(screen.getByRole('button', { name: 'Send' }));
    });
    expect(JSON.parse(fetchMock.mock.calls[0][1].body).page).toBe('launch');
  });
});

const world = {
  worldKey: 'alx',
  censusId: 'alexandria-catechetical',
  displayName: 'Alexandrian Christianity',
  cardName: 'Alexandrian Christianity',
  representativeName: 'Theon',
  place: 'Alexandria',
  eraStart: 180,
  eraEnd: 400,
  thinnessStatement: 'It knows its texts well.',
  doorwayDescription: null,
  livingTraditionFlag: false,
  starters: [],
  portraitImage: '/a.webp',
  accentColor: '#222222',
};

describe('Launch when the world list is unavailable', () => {
  afterEach(cleanup);

  it('never shows a raw world key, and hides the Table field that needs the list', () => {
    const { container } = render(<Launch {...props} error="We couldn't load the traditions just now." />);
    expect(container.textContent).not.toMatch(/\balx\b|\bdesert\b|\bpahc\b|\bijc\b/);
    expect(container.querySelector('#table-field')).toBeNull();
  });

  it('offers only seatings whose voices are all on the list', () => {
    render(<Launch {...props} worlds={[world]} />);
    expect(screen.queryByText('The school and the desert')).toBeNull();
  });

  it('offers a seating once its voices are listed, by name', () => {
    const desert = { ...world, worldKey: 'desert', representativeName: 'Abba Moses' };
    render(<Launch {...props} worlds={[world, desert]} />);
    expect(screen.getByText('Theon · Abba Moses')).toBeTruthy();
  });
});

describe('Launch retry', () => {
  afterEach(cleanup);

  it('shows Try again beside an error and calls onRetry', () => {
    const onRetry = vi.fn();
    render(<Launch {...props} error="Try again in a moment." onRetry={onRetry} />);
    fireEvent.click(screen.getByRole('button', { name: 'Try again' }));
    expect(onRetry).toHaveBeenCalledTimes(1);
  });

  it('shows no Try again when there is no error, or nothing to retry', () => {
    const { rerender } = render(<Launch {...props} onRetry={() => {}} />);
    expect(screen.queryByRole('button', { name: 'Try again' })).toBeNull();
    rerender(<Launch {...props} error="Gone." />);
    expect(screen.queryByRole('button', { name: 'Try again' })).toBeNull();
  });

  it('speaks to the participant in the heading line, not about the mark', () => {
    const { container } = render(<Launch {...props} />);
    expect(container.textContent).toContain('Choose one voice to talk with, or seat two or three at a table.');
    expect(container.textContent).not.toContain('The mark is a table');
  });
});
