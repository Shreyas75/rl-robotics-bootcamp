#!/usr/bin/env python3
"""Complete environment verification for RL Bootcamp"""

import sys
import os

print("="*50)
print("RL ROBOTICS BOOTCAMP - ENVIRONMENT CHECK")
print("="*50)

# Check Python
print(f"\n📍 Project Directory: {os.getcwd()}")
print(f"🐍 Python Path: {sys.executable}")
print(f"🐍 Python Version: {sys.version.split()[0]}")

# Test all required imports
print("\n📦 Checking Package Installations:")
print("-"*40)

status = []

# Core packages
packages_to_check = {
    'pybullet': 'PyBullet',
    'gymnasium': 'Gymnasium', 
    'stable_baselines3': 'Stable-Baselines3',
    'torch': 'PyTorch',
    'tensorboard': 'TensorBoard',
    'numpy': 'NumPy',
    'matplotlib': 'Matplotlib',
    'pandas': 'Pandas',
    'tqdm': 'TQDM',
}

for module, name in packages_to_check.items():
    try:
        pkg = __import__(module)
        version = getattr(pkg, '__version__', '✓')
        print(f"✅ {name:20} {version}")
        status.append(True)
    except ImportError:
        print(f"❌ {name:20} Not installed")
        status.append(False)

# Check GPU/MPS availability
print("\n🖥️  Compute Device Check:")
print("-"*40)
try:
    import torch
    if torch.backends.mps.is_available():
        print("✅ Apple MPS (Metal GPU) is available!")
        device = torch.device("mps")
        test_tensor = torch.ones(1, device=device)
        print(f"   Test tensor created on MPS: {test_tensor}")
    elif torch.cuda.is_available():
        print("✅ CUDA GPU is available!")
    else:
        print("⚠️  No GPU detected - will use CPU")
        print("   This is fine for the bootcamp!")
except:
    print("⚠️  Could not check GPU")

# Test Gymnasium environment
print("\n🎮 Testing Gymnasium Environment:")
print("-"*40)
try:
    import gymnasium as gym
    env = gym.make("CartPole-v1")
    obs, info = env.reset(seed=42)
    action = env.action_space.sample()
    obs, reward, done, truncated, info = env.step(action)
    env.close()
    print(f"✅ CartPole-v1 environment works!")
    print(f"   Observation shape: {obs.shape}")
    print(f"   Action space: {env.action_space}")
except Exception as e:
    print(f"❌ Gymnasium test failed: {e}")

# Test SB3 algorithms
print("\n🤖 Testing RL Algorithms:")
print("-"*40)
try:
    from stable_baselines3 import PPO, DQN, SAC, TD3, A2C
    print("✅ All SB3 algorithms available: PPO, DQN, SAC, TD3, A2C")
except Exception as e:
    print(f"❌ SB3 algorithms import failed: {e}")

# Summary
print("\n" + "="*50)
if all(status):
    print("🎉 ENVIRONMENT READY! All packages installed correctly!")
else:
    print("⚠️  Some packages missing - run pip install for failed packages")
print("="*50)
