import torch
import torch.nn as nn

from src.ops.layernorm import LayerNorm


def test_layernorm_init_params():
    m = LayerNorm(4)
    assert m.weight.shape == (4,)
    assert m.bias.shape == (4,)
    assert torch.allclose(m.weight, torch.ones(4))
    assert torch.allclose(m.bias, torch.zeros(4))
    assert m.eps == 1e-5


def test_layernorm_forward_shape_and_dtype():
    m = LayerNorm(6)
    x = torch.randn(2, 3, 6, dtype=torch.float32)
    y = m(x)
    assert y.shape == x.shape
    assert y.dtype == x.dtype


def test_layernorm_matches_pytorch_2d():
    torch.manual_seed(0)
    x = torch.randn(5, 8)
    m = LayerNorm(8, eps=1e-5)
    ref = nn.LayerNorm(8, eps=1e-5)

    # align parameters
    ref.weight.data.copy_(m.weight.data)
    ref.bias.data.copy_(m.bias.data)

    y = m(x)
    y_ref = ref(x)
    assert torch.allclose(y, y_ref, atol=1e-6, rtol=1e-5)


def test_layernorm_matches_pytorch_3d_with_random_params():
    torch.manual_seed(1)
    x = torch.randn(2, 4, 10)
    m = LayerNorm(10, eps=1e-6)
    ref = nn.LayerNorm(10, eps=1e-6)

    with torch.no_grad():
        m.weight.copy_(torch.randn_like(m.weight))
        m.bias.copy_(torch.randn_like(m.bias))
        ref.weight.copy_(m.weight)
        ref.bias.copy_(m.bias)

    y = m(x)
    y_ref = ref(x)
    assert torch.allclose(y, y_ref, atol=1e-6, rtol=1e-5)


def test_layernorm_zero_mean_unit_var_last_dim():
    torch.manual_seed(2)
    m = LayerNorm(16, eps=1e-5)
    # use identity affine to check normalization itself
    with torch.no_grad():
        m.weight.fill_(1.0)
        m.bias.zero_()

    x = torch.randn(3, 7, 16) * 5 + 2
    y = m(x)
    mean = y.mean(dim=-1)
    var = y.var(dim=-1, unbiased=False)
    assert torch.allclose(mean, torch.zeros_like(mean), atol=1e-6)
    assert torch.allclose(var, torch.ones_like(var), atol=1e-4)


def test_layernorm_backward():
    torch.manual_seed(3)
    x = torch.randn(4, 9, requires_grad=True)
    m = LayerNorm(9)
    y = m(x)
    loss = (y ** 2).sum()
    loss.backward()

    assert x.grad is not None
    assert m.weight.grad is not None
    assert m.bias.grad is not None
    assert torch.isfinite(x.grad).all()
    assert torch.isfinite(m.weight.grad).all()
    assert torch.isfinite(m.bias.grad).all()


def test_layernorm_custom_eps():
    torch.manual_seed(4)
    x = torch.randn(2, 5)
    m = LayerNorm(5, eps=1e-3)
    ref = nn.LayerNorm(5, eps=1e-3)
    y = m(x)
    y_ref = ref(x)
    assert torch.allclose(y, y_ref, atol=1e-6, rtol=1e-5)
