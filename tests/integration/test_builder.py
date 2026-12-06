import json

import pytest

from depencity import build, build_target, profile, summarize, to_dot, to_json

from .utils import (
    FIXTURES_ROOT,
    assert_fixture_sources_compile,
    assert_graph_integrity,
    read_fixture,
)


@pytest.mark.parametrize(
    "fixture",
    (
        "language_surface",
        "container_creation_policy",
        "annotation_only_binding",
        "context_entry_exceptions",
        "external_aliases",
        "returns_and_conditions",
        "expressions",
        "template_values",
        "control_flow",
        "match_case_order",
        "scopes",
        "async_and_generators",
        "resolver_cases",
        "graph_identifiers",
        "dot_label_escaping",
        "operators",
        "magic_method_boundary",
        "edge_cases",
        "boolean_short_circuit_guards",
        "conditional_expression_guards",
        "conditional_class_body",
        "conditional_class_annotations",
        "iterable_element_types",
        "visible_annotation_classes",
        "union_receiver_annotation",
        "implicit_none_returns",
        "star_import",
        "finally_context_suppression",
        "module_only",
        "recursive_flows",
        "path_count_limit",
        "attribute_call_arguments",
        "synthetic_name_collision",
        "profile_visibility",
        "call_reference_roles",
        "iteration_call_roles",
        "builtin_alias_targets",
        "decorated_callable_outputs",
        "classmethod_receivers",
        "class_instance_method_access",
        "method_receiver_lookup",
        "lambda_member_receivers",
        "implicit_class_cell",
        "private_name_controls",
        "nonlocal_class_cell",
        "generic_class_cell_shadowing",
        "async_iteration_policy",
        "parameterized_bases",
        "generic_parameterized_base",
        "generic_declaration_expressions",
        "generic_default_context",
        "generic_parameter_annotations",
        "container_annotation_arguments",
        "generic_body_bindings",
        "member_resolution_limits",
        "synthetic_call_parameter",
        "global_reassignment",
        "unbound_nonlocal",
        "comprehension_walrus_write",
        "comprehension_walrus_fallthrough",
        "metric_contract",
        "descriptors",
        "exceptions",
        "bare_except_bindings",
        "try_else_bindings",
        "loop_fallthrough",
        "loop_else_bindings",
        "global_lookup",
        "scope_navigation",
        "output_name_collision",
        "class_scopes",
        "class_member_ownership",
        "class_body_outer_fallback",
        "scope_identifier_collision",
        "bare_name_delete",
        "inheritance_cycle",
        "multiple_super",
        "conditional_base_member",
        "qualified_inherited_call",
        "non_class_base",
        "inheritance_base_binding",
        "unresolved_super_base",
        "super_outside_class",
        "comprehension_unpacking",
        "tuple_delete",
        "deep_inherited_call",
        "assert_without_message",
        "repeated_comprehension_walrus",
        "p95_paths",
        "repeated_definition_cleanup",
        "nested_typed_missing_member",
        "subscript_non_container_annotation",
        "distinct_reads",
        "named_data_consumer",
        "conditional_expression_bindings",
        "conditional_test_read_order",
        "overwrite_conditioned_bindings",
        "conditional_lambda_scope",
        "callable_outputs",
        "yield_expression_values",
        "type_alias_bindings",
        "expression_read_order",
        "global_expression_read_order",
        "function_value_call_metrics",
        "function_alias_call",
        "function_argument_call_targets",
        "unresolved_calls_with_declaration_arguments",
        "dynamic_call_argument_target",
        "receiver_type_reassignment",
        "qualified_receiver_shadowing",
        "qualified_receiver_reassignment",
        "generic_receiver_annotation",
        "type_receiver_annotation",
        "builtin_shadowing_order",
        "class_builtin_shadowing",
        "builtin_after_delete",
        "bare_name_delete_resolution",
        "comprehension_mutation_targets",
        "comprehension_iterable_binding",
        "class_comprehension_iterable",
        "cross_scope_deletion",
        "deferred_deletion_visibility",
        "guarded_deletion_visibility",
        "branch_deletion_visibility",
        "exceptional_binding_joins",
        "identity_decorated_receivers",
        "qualified_class_constructors",
        "class_valued_attribute_aliases",
        "super_constructor_boundary",
        "class_name_binding_order",
        "augmented_assignment_read_order",
        "callee_argument_rebinding",
        "attribute_call_receiver_rebinding",
        "conditional_member_value_access",
        "attribute_write_resolution",
        "typed_container_slices",
        "compound_receiver_lookup",
        "conditional_annotation_aliases",
        "saved_member_aliases",
        "callable_member_values",
        "decorated_class_cell",
        "context_entry_result_type",
        "explicit_super_arguments",
        "annotation_only_receiver_metadata",
        "constructor_aliases",
        "constructor_receiver_expression",
        "conditional_callable_values",
        "dictionary_evaluation_order",
        "unpacking_rhs_versions",
        "assignment_target_rebinding",
        "default_expression_rebinding",
        "lambda_default_rebinding",
        "captured_call_classification",
        "exception_alias_cleanup",
        "class_member_binding_versions",
        "inherited_constructor",
        "super_shadowing",
        "nested_class_lookup",
        "variadic_receiver_annotation",
        "forward_reference_annotation",
        "forward_local_annotations",
        "class_annotation_lookup",
        "assert_message",
        "match_guard_writes",
        "non_class_annotation_scope",
        "annotation_class_identity",
        "local_shadow_annotation_scope",
        "non_name_container_identity",
    ),
)
def test_builder_fixture_snapshots(fixture: str):
    prefix = f"builder/{fixture}"
    assert_fixture_sources_compile(FIXTURES_ROOT / prefix)
    scopes = build_target(FIXTURES_ROOT / prefix / 'input.py')

    assert to_dot(scopes) == read_fixture(f"{prefix}/expected_output.dot")
    document = json.loads(to_json(scopes))
    assert document == json.loads(read_fixture(f"{prefix}/expected_output.graph.json"))
    assert_graph_integrity(document)
    assert summarize(scopes) == json.loads(
        read_fixture(f"{prefix}/expected_output.summary.json")
    )


def test_builder_rejects_invalid_python_fixture():
    with pytest.raises(SyntaxError) as error:
        build(read_fixture("builder/invalid_syntax/input.py"))

    assert {"exception": type(error.value).__name__} == json.loads(
        read_fixture("builder/invalid_syntax/expected_output.error.json")
    )


def test_loop_guard_spellings_have_equal_expression_paths():
    root = build_target(FIXTURES_ROOT / 'builder/loop_fallthrough/input.py')
    counts = {
        scope.name: profile(scope).graph__paths__expressions__count
        for scope in root.walk_scopes() if scope.name in {'positive', 'implicit', 'explicit'}
    }
    assert counts['positive'] == counts['implicit'] == counts['explicit']
