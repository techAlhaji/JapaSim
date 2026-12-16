"use client";

export type SoundCue =
  | "click"
  | "takeoff"
  | "touchdown"
  | "radarPing"
  | "choicePositive"
  | "choiceNegative"
  | "choiceNeutral"
  | "monthAdvance"
  | "victory"
  | "gameover";

let sharedCtx: AudioContext | null = null;

function getAudioContext(): AudioContext | null {
  if (typeof window === "undefined") return null;
  const Ctor =
    window.AudioContext ||
    (window as unknown as { webkitAudioContext?: typeof AudioContext })
      .webkitAudioContext;
  if (!Ctor) return null;
  try {
    if (!sharedCtx) {
      sharedCtx = new Ctor();
    }
    if (sharedCtx.state === "suspended") {
      void sharedCtx.resume();
    }
    return sharedCtx;
  } catch {
    return null;
  }
}

function playTone(
  ctx: AudioContext,
  freq: number,
  startOffset: number,
  duration: number,
  volume: number,
  type: OscillatorType = "sine",
  endFreq?: number
) {
  const now = ctx.currentTime + startOffset;
  const osc = ctx.createOscillator();
  const gain = ctx.createGain();
  osc.type = type;
  osc.frequency.setValueAtTime(freq, now);
  if (endFreq !== undefined) {
    osc.frequency.exponentialRampToValueAtTime(Math.max(20, endFreq), now + duration);
  }
  gain.gain.setValueAtTime(0.0001, now);
  gain.gain.linearRampToValueAtTime(volume, now + Math.min(0.02, duration * 0.25));
  gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);

  osc.connect(gain);
  gain.connect(ctx.destination);
  osc.start(now);
  osc.stop(now + duration + 0.02);
}

function playJetWhoosh(ctx: AudioContext, startOffset: number, duration: number, peakGain: number) {
  const sampleRate = ctx.sampleRate;
  const length = Math.floor(sampleRate * duration);
  const buffer = ctx.createBuffer(1, length, sampleRate);
  const data = buffer.getChannelData(0);
  for (let i = 0; i < length; i++) {
    data[i] = (Math.random() * 2 - 1) * 0.6;
  }

  const noise = ctx.createBufferSource();
  noise.buffer = buffer;

  const filter = ctx.createBiquadFilter();
  filter.type = "bandpass";
  filter.Q.value = 1.8;

  const now = ctx.currentTime + startOffset;
  filter.frequency.setValueAtTime(160, now);
  filter.frequency.exponentialRampToValueAtTime(780, now + duration * 0.65);
  filter.frequency.exponentialRampToValueAtTime(240, now + duration);

  const gain = ctx.createGain();
  gain.gain.setValueAtTime(0.0001, now);
  gain.gain.linearRampToValueAtTime(peakGain, now + duration * 0.35);
  gain.gain.exponentialRampToValueAtTime(0.0001, now + duration);

  noise.connect(filter);
  filter.connect(gain);
  gain.connect(ctx.destination);

  noise.start(now);
  noise.stop(now + duration + 0.02);
}

export function playSound(cue: SoundCue, enabled: boolean): void {
  if (!enabled) return;
  const ctx = getAudioContext();
  if (!ctx) return;

  try {
    switch (cue) {
      case "click":
        // Crisp avionics switch detent
        playTone(ctx, 740, 0, 0.045, 0.04, "triangle", 520);
        break;

      case "takeoff":
        // Classic two-tone cabin boarding chime (G5 -> E5) + smooth jet spool whoosh
        playTone(ctx, 784, 0.0, 0.24, 0.065, "sine");
        playTone(ctx, 659.25, 0.16, 0.36, 0.065, "sine");
        playJetWhoosh(ctx, 0.22, 2.2, 0.055);
        playTone(ctx, 110, 0.25, 2.0, 0.025, "sawtooth", 260);
        break;

      case "touchdown":
        // Warm cabin arrival chime (E5 -> G5 -> C6) + subtle gear touchdown thump
        playTone(ctx, 95, 0.0, 0.14, 0.05, "sine", 42);
        playTone(ctx, 659.25, 0.12, 0.18, 0.055, "sine");
        playTone(ctx, 783.99, 0.26, 0.22, 0.055, "sine");
        playTone(ctx, 1046.5, 0.42, 0.38, 0.06, "sine");
        break;

      case "radarPing":
        // Soft cockpit phase-transition ping
        playTone(ctx, 987.77, 0.0, 0.12, 0.03, "sine", 880);
        break;

      case "choicePositive":
        // Bright ascending fintech confirmation
        playTone(ctx, 523.25, 0, 0.12, 0.05, "sine");
        playTone(ctx, 659.25, 0.08, 0.16, 0.055, "sine");
        break;

      case "choiceNegative":
        // Subtle low-register debit confirmation
        playTone(ctx, 340, 0, 0.11, 0.045, "triangle", 260);
        playTone(ctx, 250, 0.08, 0.15, 0.04, "sine");
        break;

      case "choiceNeutral":
        // Clean telemetry confirmation ping
        playTone(ctx, 587.33, 0, 0.1, 0.045, "sine");
        break;

      case "monthAdvance":
        // Waypoint radar chime
        playTone(ctx, 880, 0, 0.09, 0.035, "sine", 1046.5);
        break;

      case "victory":
        // Warm triumphant 4-note arrival chord
        playTone(ctx, 523.25, 0.0, 0.22, 0.055, "sine");
        playTone(ctx, 659.25, 0.11, 0.24, 0.055, "sine");
        playTone(ctx, 783.99, 0.22, 0.28, 0.06, "sine");
        playTone(ctx, 1046.5, 0.34, 0.48, 0.065, "sine");
        break;

      case "gameover":
        // Somber descending avionics warning tone
        playTone(ctx, 440, 0.0, 0.22, 0.055, "triangle", 392);
        playTone(ctx, 349.23, 0.18, 0.26, 0.055, "triangle", 293.66);
        playTone(ctx, 261.63, 0.38, 0.45, 0.06, "sine", 196);
        break;
    }
  } catch {
    // Gracefully ignore audio errors
  }
}
