import { ref } from 'vue'

class AudioManager {
  private static instance: AudioManager
  private bgmAudio: HTMLAudioElement | null = null
  private sfxEnabled = ref(true)
  private bgmEnabled = ref(true)
  private isMuted = ref(false)
  private volume = ref(0.5)

  private constructor() {
    this.initBgm()
  }

  public static getInstance(): AudioManager {
    if (!AudioManager.instance) {
      AudioManager.instance = new AudioManager()
    }
    return AudioManager.instance
  }

  private initBgm() {
    this.bgmAudio = new Audio('/sounds/ambient.mp3')
    this.bgmAudio.loop = true
    this.bgmAudio.volume = 0 // Start silent for fade in
  }

  // 播放背景音乐（带淡入）
  public playBgm() {
    if (!this.bgmAudio || !this.bgmEnabled.value || this.isMuted.value) return

    this.bgmAudio.play().then(() => {
      this.fadeInBgm()
    }).catch(e => {
      console.warn('Autoplay prevented. User interaction required first.', e)
    })
  }

  private fadeInBgm() {
    if (!this.bgmAudio) return
    let vol = 0
    const interval = setInterval(() => {
      if (!this.bgmAudio) {
        clearInterval(interval)
        return
      }
      vol += 0.05
      if (vol >= this.volume.value * 0.6) { // BGM volume slightly lower
        this.bgmAudio.volume = this.volume.value * 0.6
        clearInterval(interval)
      } else {
        this.bgmAudio.volume = vol
      }
    }, 100)
  }

  public stopBgm() {
    if (this.bgmAudio) {
      this.bgmAudio.pause()
      this.bgmAudio.currentTime = 0
    }
  }

  // 播放音效
  public playSfx(name: 'click' | 'shuffle' | 'draw' | 'flip' | 'magic') {
    if (!this.sfxEnabled.value || this.isMuted.value) return

    const audio = new Audio(`/sounds/${name}.mp3`)
    audio.volume = this.volume.value
    audio.play().catch(e => console.warn('SFX play failed', e))
  }

  // 全局静音开关
  public toggleMute() {
    this.isMuted.value = !this.isMuted.value
    if (this.isMuted.value) {
      this.bgmAudio?.pause()
    } else {
      if (this.bgmEnabled.value) this.playBgm()
    }
    return this.isMuted.value
  }

  public setVolume(val: number) {
    this.volume.value = Math.max(0, Math.min(1, val))
    if (this.bgmAudio) {
      this.bgmAudio.volume = this.volume.value * 0.6
    }
  }
  
  public get isMutedState() {
      return this.isMuted
  }
}

export const audioManager = AudioManager.getInstance()
