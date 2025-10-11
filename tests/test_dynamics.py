import pytest
import torch

from dynamics import Allocation


@pytest.fixture
def allocation():
    num_envs = 2
    arm_length = 0.1
    thrust_coeff = 1e-6
    drag_coeff = 1e-7

    return Allocation(
        num_envs=num_envs,
        arm_length=arm_length,
        thrust_coeff=thrust_coeff,
        drag_coeff=drag_coeff,
    ), num_envs


def test_allocation_matrix_shape(allocation):
    alloc, num_envs = allocation
    assert alloc._allocation_matrix.shape == (num_envs, 4, 4)


def test_compute_output_shape(allocation):
    alloc, num_envs = allocation
    omega = torch.ones(num_envs, 4)
    result = alloc.compute(omega)
    assert result.shape == (num_envs, 4)


def test_balanced_rotors_generate_only_thrust(allocation):
    alloc, num_envs = allocation
    omega = torch.full((num_envs, 4), 100.0)
    thrust_torque = alloc.compute(omega)
    total_thrust = thrust_torque[:, 0]
    torques = thrust_torque[:, 1:]
    assert torch.all(total_thrust > 0)
    assert torch.allclose(torques, torch.zeros_like(torques), atol=1e-6)


def test_unbalanced_rotors_generate_torque(allocation):
    alloc, num_envs = allocation
    omega = torch.tensor([[100.0, 50.0, 100.0, 50.0]]).repeat(num_envs, 1)
    thrust_torque = alloc.compute(omega)
    torques = thrust_torque[:, 1:]
    assert torch.any(torch.abs(torques) > 0)
