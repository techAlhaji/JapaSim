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

interface FlightAmbienceNodes {
  masterGain: GainNode;
  noiseGain: GainNode;
  noiseFilter: BiquadFilterNode;
  noiseSource: AudioBufferSourceNode;
  droneOsc1: OscillatorNode;
  droneOsc2: OscillatorNode;
  droneGain: GainNode;
  droneFilter: BiquadFilterNode;
}

let activeFlightAmbience: FlightAmbienceNodes | null = null;

export function stopFlightAmbience(): void {
  const nodes = activeFlightAmbience;
  activeFlightAmbience = null;
  if (!nodes || !sharedCtx) return;
  try {
    const now = sharedCtx.currentTime;
    nodes.masterGain.gain.cancelScheduledValues(now);
    nodes.masterGain.gain.setValueAtTime(
      Math.max(0.0001, nodes.masterGain.gain.value),
      now
    );
    nodes.masterGain.gain.exponentialRampToValueAtTime(0.0001, now + 0.25);
    window.setTimeout(() => {
      try {
        nodes.noiseSource.stop();
        nodes.droneOsc1.stop();
        nodes.droneOsc2.stop();
        nodes.masterGain.disconnect();
      } catch {
        // already stopped
      }
    }, 300);
  } catch {
    // ignore audio teardown errors
  }
}

export function startFlightAmbience(enabled: boolean): void {
  stopFlightAmbience();
  if (!enabled) return;
  const ctx = getAudioContext();
  if (!ctx) return;

  try {
    const now = ctx.currentTime;
    const masterGain = ctx.createGain();
    masterGain.gain.setValueAtTime(0.0001, now);
    masterGain.gain.linearRampToValueAtTime(0.11, now + 1.2);
    masterGain.connect(ctx.destination);

    // Seamless 4-second brown/pink-weighted noise buffer for realistic jet airflow
    const durationSec = 4;
    const length = Math.floor(ctx.sampleRate * durationSec);
    const buffer = ctx.createBuffer(1, length, ctx.sampleRate);
    const data = buffer.getChannelData(0);
    let lastOut = 0;
    for (let i = 0; i < length; i++) {
      const white = Math.random() * 2 - 1;
      lastOut = (lastOut + 0.06 * white) / 1.06;
      data[i] = Math.max(-1, Math.min(1, lastOut * 2.6 + white * 0.18));
    }

    const noiseSource = ctx.createBufferSource();
    noiseSource.buffer = buffer;
    noiseSource.loop = true;

    const noiseFilter = ctx.createBiquadFilter();
    noiseFilter.type = "bandpass";
    noiseFilter.frequency.setValueAtTime(220, now);
    noiseFilter.Q.setValueAtTime(0.85, now);

    const noiseGain = ctx.createGain();
    noiseGain.gain.setValueAtTime(0.45, now);

    noiseSource.connect(noiseFilter);
    noiseFilter.connect(noiseGain);
    noiseGain.connect(masterGain);

    // Warm dual low-register jet turbine hum
    const droneFilter = ctx.createBiquadFilter();
    droneFilter.type = "lowpass";
    droneFilter.frequency.setValueAtTime(175, now);

    const droneGain = ctx.createGain();
    droneGain.gain.setValueAtTime(0.18, now);

    const droneOsc1 = ctx.createOscillator();
    droneOsc1.type = "sawtooth";
    droneOsc1.frequency.setValueAtTime(56, now);

    const droneOsc2 = ctx.createOscillator();
    droneOsc2.type = "triangle";
    droneOsc2.frequency.setValueAtTime(112.5, now);

    droneOsc1.connect(droneFilter);
    droneOsc2.connect(droneFilter);
    droneFilter.connect(droneGain);
    droneGain.connect(masterGain);

    noiseSource.start(now);
    droneOsc1.start(now);
    droneOsc2.start(now);

    activeFlightAmbience = {
      masterGain,
      noiseGain,
      noiseFilter,
      noiseSource,
      droneOsc1,
      droneOsc2,
      droneGain,
      droneFilter,
    };
  } catch {
    activeFlightAmbience = null;
  }
}

export function updateFlightAmbience(progress: number, enabled: boolean): void {
  if (!enabled) {
    if (activeFlightAmbience) stopFlightAmbience();
    return;
  }
  if (!activeFlightAmbience) {
    startFlightAmbience(true);
  }
  const nodes = activeFlightAmbience;
  if (!nodes || !sharedCtx) return;

  try {
    const now = sharedCtx.currentTime;
    const p = Math.max(0, Math.min(1, progress));

    let targetNoiseFreq = 220;
    let targetDroneFreq = 56;
    let targetMaster = 0.08;

    if (p < 0.16) {
      // Gate & taxi: gentle APU hum
      const t = p / 0.16;
      targetNoiseFreq = 200 + t * 90;
      targetDroneFreq = 54 + t * 10;
      targetMaster = 0.065 + t * 0.03;
    } else if (p < 0.36) {
      // Runway takeoff spool & climb thrust surge
      const t = (p - 0.16) / 0.2;
      targetNoiseFreq = 290 + t * 340;
      targetDroneFreq = 64 + t * 34;
      targetMaster = 0.095 + t * 0.055;
    } else if (p < 0.76) {
      // Smooth 38,000 ft cabin cruise
      targetNoiseFreq = 370 + Math.sin(p * 18) * 18;
      targetDroneFreq = 78;
      targetMaster = 0.11;
    } else if (p < 0.96) {
      // Final descent throttle-back
      const t = (p - 0.76) / 0.2;
      targetNoiseFreq = 370 - t * 140;
      targetDroneFreq = 78 - t * 22;
      targetMaster = 0.11 - t * 0.035;
    } else {
      // Touchdown fade
      targetNoiseFreq = 190;
      targetDroneFreq = 52;
      targetMaster = 0.03;
    }

    nodes.noiseFilter.frequency.setTargetAtTime(targetNoiseFreq, now, 0.25);
    nodes.droneOsc1.frequency.setTargetAtTime(targetDroneFreq, now, 0.25);
    nodes.droneOsc2.frequency.setTargetAtTime(targetDroneFreq * 2.01, now, 0.25);
    nodes.masterGain.gain.setTargetAtTime(targetMaster, now, 0.25);
  } catch {
    // ignore modulation errors
  }
}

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
