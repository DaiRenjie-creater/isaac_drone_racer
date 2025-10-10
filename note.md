# 复现笔记
## 配置
```sh
docker build -f docker/simulation.dockerfile \
  --build-arg ISAACSIM_VERSION=4.5.0 \
  --build-arg ISAACLAB_REPO=https://github.com/isaac-sim/IsaacLab.git \
  --build-arg ISAACLAB_REF=v2.1.0 \
  --network=host --progress=plain \
  -t isaaclab_image:v0 .

xhost +local:root

docker run --name test-isaaclab -itd --privileged --gpus all --network host \
  --entrypoint bash \
  -e ACCEPT_EULA=Y -e PRIVACY_CONSENT=Y \
  -e DISPLAY -e QT_X11_NO_MITSHM=1 \
  -v $HOME/.Xauthority:/root/.Xauthority \
  -v /tmp/.X11-unix:/tmp/.X11-unix \
  -v ~/docker/isaac-sim/cache/kit:/isaac-sim/kit/cache:rw \
  -v ~/docker/isaac-sim/cache/ov:/root/.cache/ov:rw \
  -v ~/docker/isaac-sim/cache/pip:/root/.cache/pip:rw \
  -v ~/docker/isaac-sim/cache/glcache:/root/.cache/nvidia/GLCache:rw \
  -v ~/docker/isaac-sim/cache/computecache:/root/.nv/ComputeCache:rw \
  -v ~/docker/isaac-sim/logs:/root/.nvidia-omniverse/logs:rw \
  -v ~/docker/isaac-sim/data:/root/.local/share/ov/data:rw \
  -v ~/docker/isaac-sim/documents:/root/Documents:rw \
  -v /home/dzp/projects/isaac_drone_racer:/workspace/isaac_drone_racer \
  isaaclab_image:v0

docker exec -it test-isaaclab /bin/bash



# 可以测试GUI和RL功能是否正常: 
# export DISPLAY=:0
# python isaaclab/scripts/tutorials/00_sim/log_time.py
# python scripts/reinforcement_learning/rsl_rl/train.py --task=Isaac-Ant-v0 --headless

cd isaac_drone_racer && ${ISAACLAB_PATH}/isaaclab.sh -p -m pip install -e .

python3 scripts/rl/train.py --task Isaac-Drone-Racer-v0 --headless --num_envs 4096
# python3 scripts/rl/train.py --task Isaac-Drone-Racer-v0 --headless --num_envs 4096 env.actions.control_action.use_motor_model=False


```