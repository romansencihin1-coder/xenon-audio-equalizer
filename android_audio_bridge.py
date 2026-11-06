import sys
from jnius import autoclass, PythonJavaClass, java_method

class AudioEngine:
    def __init__(self):
        self.initialized = False
        self.session_id = 0
        
        self.env_reverb = None
        self.bass_boost = None
        self.virtualizer = None
        self.equalizer = None
        self.loudness_enhancer = None
        
        self.nebula_level = 0.0
        self.bass_level = 0.0
        self.spatial_level = 0.0
        self.air_level = 0.0
        self.overdrive_level = 0.0
        
        self._init_android_classes()
        self._init_audio_effects()
    
    def _init_android_classes(self):
        try:
            self.EnvironmentalReverb = autoclass('android.media.audiofx.EnvironmentalReverb')
            self.BassBoost = autoclass('android.media.audiofx.BassBoost')
            self.Virtualizer = autoclass('android.media.audiofx.Virtualizer')
            self.Equalizer = autoclass('android.media.audiofx.Equalizer')
            self.LoudnessEnhancer = autoclass('android.media.audiofx.LoudnessEnhancer')
            self.AudioEffect = autoclass('android.media.audiofx.AudioEffect')
            self.initialized = True
        except Exception as e:
            print(f"Failed to load Android audiofx classes: {e}")
            self.initialized = False
    
    def _init_audio_effects(self):
        if not self.initialized:
            return
        
        try:
            self.env_reverb = self.EnvironmentalReverb(0, self.session_id)
            self.env_reverb.setEnabled(True)
        except Exception as e:
            print(f"EnvironmentalReverb init failed: {e}")
            self.env_reverb = None
        
        try:
            self.bass_boost = self.BassBoost(0, self.session_id)
            self.bass_boost.setEnabled(True)
        except Exception as e:
            print(f"BassBoost init failed: {e}")
            self.bass_boost = None
        
        try:
            self.virtualizer = self.Virtualizer(0, self.session_id)
            self.virtualizer.setEnabled(True)
        except Exception as e:
            print(f"Virtualizer init failed: {e}")
            self.virtualizer = None
        
        try:
            self.equalizer = self.Equalizer(0, self.session_id)
            self.equalizer.setEnabled(True)
        except Exception as e:
            print(f"Equalizer init failed: {e}")
            self.equalizer = None
        
        try:
            self.loudness_enhancer = self.LoudnessEnhancer(0)
            self.loudness_enhancer.setEnabled(True)
        except Exception as e:
            print(f"LoudnessEnhancer init failed: {e}")
            self.loudness_enhancer = None
    
    def activate_all(self):
        if not self.initialized:
            return
        
        for effect in [self.env_reverb, self.bass_boost, self.virtualizer, self.equalizer, self.loudness_enhancer]:
            if effect:
                try:
                    effect.setEnabled(True)
                except:
                    pass
    
    def deactivate_all(self):
        if not self.initialized:
            return
        
        for effect in [self.env_reverb, self.bass_boost, self.virtualizer, self.equalizer, self.loudness_enhancer]:
            if effect:
                try:
                    effect.setEnabled(False)
                except:
                    pass
    
    def set_nebula_echo(self, level):
        self.nebula_level = max(0.0, min(1.0, level))
        if not self.env_reverb:
            return
        
        try:
            decay_time = int(1000 + self.nebula_level * 6000)
            self.env_reverb.setDecayTime(decay_time)
            
            reflections_level = int(-1000 + self.nebula_level * 2000)
            self.env_reverb.setReflectionsLevel(reflections_level)
            
            room_level = int(-1000 + self.nebula_level * 2000)
            self.env_reverb.setRoomLevel(room_level)
            
            decay_hf_ratio = int(100 + self.nebula_level * 900)
            self.env_reverb.setDecayHFRatio(decay_hf_ratio)
            
            reflections_delay = int(self.nebula_level * 300)
            self.env_reverb.setReflectionsDelay(reflections_delay)
            
            reverb_delay = int(self.nebula_level * 200)
            self.env_reverb.setReverbDelay(reverb_delay)
            
            diffusion = int(self.nebula_level * 1000)
            self.env_reverb.setDiffusion(diffusion)
            
            density = int(self.nebula_level * 1000)
            self.env_reverb.setDensity(density)
        except Exception as e:
            print(f"Nebula Echo error: {e}")
    
    def set_black_hole_bass(self, level):
        self.bass_level = max(0.0, min(1.0, level))
        
        if self.bass_boost:
            try:
                strength = int(self.bass_level * 1000)
                self.bass_boost.setStrength(strength)
            except Exception as e:
                print(f"BassBoost error: {e}")
        
        if self.equalizer:
            try:
                num_bands = self.equalizer.getNumberOfBands()
                center_freqs = []
                for i in range(num_bands):
                    center_freqs.append(self.equalizer.getCenterFreq(i))
                
                min_level = self.equalizer.getBandLevelRange()[0]
                max_level = self.equalizer.getBandLevelRange()[1]
                
                for i, freq in enumerate(center_freqs):
                    if freq < 60:
                        gain = int(max_level * self.bass_level)
                    elif 230 <= freq <= 300:
                        gain = int(min_level + (max_level - min_level) * (1.0 - self.bass_level))
                        gain = min(gain, -1500)
                    elif freq < 230:
                        gain = int(max_level * self.bass_level * 0.8)
                    else:
                        gain = 0
                    
                    gain = max(min_level, min(max_level, gain))
                    self.equalizer.setBandLevel(i, gain)
            except Exception as e:
                print(f"Equalizer Bass error: {e}")
    
    def set_void_spatial(self, level):
        self.spatial_level = max(0.0, min(1.0, level))
        if not self.virtualizer:
            return
        
        try:
            strength = int(self.spatial_level * 1000)
            self.virtualizer.setStrength(strength)
        except Exception as e:
            print(f"Virtualizer error: {e}")
    
    def set_cosmic_air(self, level):
        self.air_level = max(0.0, min(1.0, level))
        if not self.equalizer:
            return
        
        try:
            num_bands = self.equalizer.getNumberOfBands()
            center_freqs = []
            for i in range(num_bands):
                center_freqs.append(self.equalizer.getCenterFreq(i))
            
            min_level = self.equalizer.getBandLevelRange()[0]
            max_level = self.equalizer.getBandLevelRange()[1]
            
            high_band_indices = []
            for i, freq in enumerate(center_freqs):
                if freq >= 4000:
                    high_band_indices.append(i)
            
            high_band_indices.sort(key=lambda x: center_freqs[x], reverse=True)
            target_bands = high_band_indices[:2] if len(high_band_indices) >= 2 else high_band_indices
            
            for i in range(num_bands):
                if i in target_bands:
                    gain = int(max_level * self.air_level)
                else:
                    current = self.equalizer.getBandLevel(i)
                    gain = current
                
                gain = max(min_level, min(max_level, gain))
                self.equalizer.setBandLevel(i, gain)
        except Exception as e:
            print(f"Cosmic Air error: {e}")
    
    def set_xenon_overdrive(self, level):
        self.overdrive_level = max(0.0, min(1.0, level))
        if not self.loudness_enhancer:
            return
        
        try:
            target_gain = int(self.overdrive_level * 2500)
            self.loudness_enhancer.setTargetGain(target_gain)
        except Exception as e:
            print(f"LoudnessEnhancer error: {e}")
    
    def on_pause(self):
        self.deactivate_all()
    
    def on_stop(self):
        self.deactivate_all()
        
        for effect in [self.env_reverb, self.bass_boost, self.virtualizer, self.equalizer, self.loudness_enhancer]:
            if effect:
                try:
                    effect.release()
                except:
                    pass
        
        self.env_reverb = None
        self.bass_boost = None
        self.virtualizer = None
        self.equalizer = None
        self.loudness_enhancer = None