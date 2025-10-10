
import sys
import os
from utils.textProcessing import parse_descriptor, parse_full_method_name


def test_none_method():
    descriptor = "()V"
    params, ret = parse_descriptor(descriptor)
    assert params == []
    assert ret == "V"


def test_simple_method():
    descriptor = "(Ldfjg6/Gtr6H/B66gGh; J)V"
    params, ret = parse_descriptor(descriptor)
    assert params == ["Ldfjg6/Gtr6H/B66gGh", "J"]
    assert ret == "V"


def test_basic_types():
    descriptor = "(IZBC)I"
    params, ret = parse_descriptor(descriptor)
    assert params == ["I", "Z", "B", "C"]
    assert ret == "I"


def test_object_types():
    descriptor = "(Ljava/lang/String;Ljava/util/Map;)Z"
    params, ret = parse_descriptor(descriptor)
    assert params == ["Ljava/lang/String", "Ljava/util/Map"]
    assert ret == "Z"


def test_array_types():
    descriptor = "([I[[Ljava/lang/String; Landroid/content/Context; Ljava/lang/String; Ljava/lang/String; Z)V"
    params, ret = parse_descriptor(descriptor)
    assert params == ["[I", "[[Ljava/lang/String", "Landroid/content/Context",
                      "Ljava/lang/String", "Ljava/lang/String", "Z"]
    assert ret == "V"


def test_with_spaces():
    descriptor = "(Ljava/lang/String; [Ljava/util/List;)V"
    params, ret = parse_descriptor(descriptor)
    assert params == ["Ljava/lang/String", "[Ljava/util/List"]
    assert ret == "V"


def test_parse_full_method_name():
    full_method_name = "Lcom/bytedance/pangle/transform/ZeusTransformUtils;->inflate(Landroid/content/Context;ILandroid/view/ViewGroup;Ljava/lang/String;)Landroid/view/View;"

    class_part, method_name, params, return_type = parse_full_method_name(
        full_method_name)

    # 验证解析结果
    assert class_part == "Lcom/bytedance/pangle/transform/ZeusTransformUtils;"
    assert method_name == "inflate"
    assert params == [
        "Landroid/content/Context",
        "I",
        "Landroid/view/ViewGroup",
        "Ljava/lang/String"
    ]
    assert return_type == "Landroid/view/View;"

    print("All tests passed.")
