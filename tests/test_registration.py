import pytest
import sqlite3
import os
from registration.registration import create_db, add_user, authenticate_user, display_users

@pytest.fixture(scope="module")
def setup_database():
    """Fixture untuk menyiapkan database sebelum pengujian dan membersihkannya setelah selesai."""
    create_db()
    yield
    try:
        os.remove('users.db')
    except PermissionError:
        pass

@pytest.fixture
def connection():
    """Fixture untuk mendapatkan koneksi database dan menutupnya setelah pengujian."""
    conn = sqlite3.connect('users.db')
    yield conn
    conn.close()


def test_create_db(setup_database, connection):
    """Menguji pembuatan database dan tabel pengguna."""
    cursor = connection.cursor()
    cursor.execute("SELECT name FROM sqlite_master WHERE type='table' AND name='users';")
    table_exists = cursor.fetchone()
    assert table_exists, "Tabel 'users' harus ada dalam database."

def test_add_new_user(setup_database, connection):
    """Menguji penambahan pengguna baru."""
    add_user('testuser', 'testuser@example.com', 'password123')
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username='testuser';")
    user = cursor.fetchone()
    assert user, "Pengguna harus ditambahkan ke database."

def test_add_existing_user(setup_database, connection):
    """Menguji penambahan pengguna dengan nama pengguna yang sudah ada."""
    add_user('existinguser', 'existinguser@example.com', 'password123')
    add_user('existinguser', 'another@example.com', 'anotherpassword')
    cursor = connection.cursor()
    cursor.execute("SELECT * FROM users WHERE username='existinguser';")
    users = cursor.fetchall()
    assert len(users) == 1, "Hanya satu pengguna dengan nama pengguna yang sama seharusnya ada."

def test_authenticate_user(setup_database, connection):
    """Menguji keberhasilan autentikasi pengguna."""
    add_user('testuser', 'testuser@example.com', 'password123')
    result = authenticate_user('testuser', 'password123')
    assert result, "Autentikasi harus berhasil."

def test_authenticate_nonexistent_user(setup_database, connection):
    """Menguji autentikasi pengguna yang tidak ada."""
    result = authenticate_user('nonexistentuser', 'password123')
    assert not result, "Autentikasi harus gagal untuk pengguna yang tidak ada."

def test_authenticate_wrong_password(setup_database, connection):
    """Menguji autentikasi dengan kata sandi yang salah."""
    add_user('testuser', 'testuser@example.com', 'password123')
    result = authenticate_user('testuser', 'wrongpassword')
    assert not result, "Autentikasi harus gagal dengan kata sandi yang salah."

    def test_display_users(setup_database, connection):
        """Menguji penampilan daftar pengguna."""
    add_user('testuser', 'testuser@example.com', 'password123')
    result = display_users()          
    assert result, "Daftar pengguna harus ditampilkan."

#def test_showusers(capsys):
#[kode]
#captured = capsys.readouterr()
#assert [hal yang di assert] in captured.out