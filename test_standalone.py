"""
Standalone test script to verify MCPEasy functionality without MCP server dependency.
"""
import asyncio
from mcpeasy import connect, MCPClient, MCPResponse


def test_imports():
    """Test that all imports work correctly."""
    print("✅ Test 1: Imports successful")
    return True


def test_connect_function():
    """Test the connect() function."""
    client = connect("python -m test_server")
    assert isinstance(client, MCPClient)
    assert client.command == ["python", "-m", "test_server"]
    print("✅ Test 2: connect() function works correctly")
    return True


def test_command_parsing():
    """Test that commands are parsed correctly."""
    test_cases = [
        ("python -m server", ["python", "-m", "server"]),
        ("node index.js --port 3000", ["node", "index.js", "--port", "3000"]),
        ("uvx server --debug", ["uvx", "server", "--debug"]),
    ]
    
    for cmd, expected in test_cases:
        client = connect(cmd)
        assert client.command == expected, f"Failed for: {cmd}"
    
    print("✅ Test 3: Command parsing works correctly")
    return True


def test_response_dataclass():
    """Test MCPResponse dataclass."""
    # Success response
    resp1 = MCPResponse(success=True, content="Hello, World!")
    assert resp1.success == True
    assert resp1.content == "Hello, World!"
    assert resp1.error is None
    
    # Error response
    resp2 = MCPResponse(success=False, content="", error="Connection failed")
    assert resp2.success == False
    assert resp2.content == ""
    assert resp2.error == "Connection failed"
    
    print("✅ Test 4: MCPResponse dataclass works correctly")
    return True


def test_client_attributes():
    """Test MCPClient attributes."""
    client = connect("python -m my_server")
    
    # Check attributes exist
    assert hasattr(client, 'command')
    assert hasattr(client, 'session')
    assert hasattr(client, 'exit_stack')
    assert hasattr(client, 'call')
    assert hasattr(client, 'list_tools')
    assert hasattr(client, 'close')
    
    # Check initial state
    assert client.session is None
    
    print("✅ Test 5: MCPClient attributes and methods exist")
    return True


def test_version():
    """Test package version."""
    import mcpeasy
    assert hasattr(mcpeasy, '__version__')
    assert mcpeasy.__version__ == "0.1.0"
    print(f"✅ Test 6: Version check passed (v{mcpeasy.__version__})")
    return True


def test_package_metadata():
    """Test package metadata."""
    import mcpeasy
    assert hasattr(mcpeasy, '__author__')
    assert hasattr(mcpeasy, '__license__')
    assert mcpeasy.__license__ == "MIT"
    print("✅ Test 7: Package metadata present")
    return True


async def test_client_lifecycle():
    """Test client lifecycle (without actual server)."""
    client = connect("echo test")
    
    # Test that we can create the client
    assert client is not None
    assert isinstance(client, MCPClient)
    
    # Test close doesn't crash
    await client.close()
    
    print("✅ Test 8: Client lifecycle works")
    return True


def main():
    """Run all tests."""
    print("🧪 MCPEasy Standalone Test Suite\n")
    print("="*60)
    
    tests = [
        test_imports,
        test_connect_function,
        test_command_parsing,
        test_response_dataclass,
        test_client_attributes,
        test_version,
        test_package_metadata,
    ]
    
    passed = 0
    failed = 0
    
    # Run synchronous tests
    for test in tests:
        try:
            test()
            passed += 1
        except Exception as e:
            print(f"❌ {test.__name__} failed: {e}")
            failed += 1
    
    # Run async tests
    async_tests = [test_client_lifecycle]
    for test in async_tests:
        try:
            asyncio.run(test())
            passed += 1
        except Exception as e:
            print(f"❌ {test.__name__} failed: {e}")
            failed += 1
    
    print("\n" + "="*60)
    print(f"📊 Results: {passed} passed, {failed} failed")
    
    if failed == 0:
        print("🎉 All tests passed!")
        return 0
    else:
        print("⚠️  Some tests failed")
        return 1


if __name__ == "__main__":
    exit(main())
