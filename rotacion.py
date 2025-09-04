import numpy as np

def rot_x(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Rota un punto en 3D alrededor del eje X un ángulo theta.

    Parameters:
        x (float): coordenada X del punto.
        y (float): coordenada Y del punto.
        z (float): coordenada Z del punto.
        theta (float): ángulo de rotación en radianes.

    Returns:
        np.ndarray: vector rotado como array de 3 elementos [x', y', z'].
    """
    p = np.array([x, y, z])
    R = np.array([
        [1, 0, 0],
        [0, np.cos(theta), -np.sin(theta)],
        [0, np.sin(theta), np.cos(theta)]
    ])
    return R @ p


def rot_y(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Rota un punto en 3D alrededor del eje Y un ángulo theta.

    Parameters:
        x (float): coordenada X del punto.
        y (float): coordenada Y del punto.
        z (float): coordenada Z del punto.
        theta (float): ángulo de rotación en radianes.

    Returns:
        np.ndarray: vector rotado como array de 3 elementos [x', y', z'].
    """
    p = np.array([x, y, z])
    R = np.array([
        [np.cos(theta), 0, np.sin(theta)],
        [0, 1, 0],
        [-np.sin(theta), 0, np.cos(theta)]
    ])
    return R @ p


def rot_z(x: float, y: float, z: float, theta: float) -> np.ndarray:
    """
    Rota un punto en 3D alrededor del eje Z un ángulo theta.

    Parameters:
        x (float): coordenada X del punto.
        y (float): coordenada Y del punto.
        z (float): coordenada Z del punto.
        theta (float): ángulo de rotación en radianes.

    Returns:
        np.ndarray: vector rotado como array de 3 elementos [x', y', z'].
    """
    p = np.array([x, y, z])
    R = np.array([
        [np.cos(theta), -np.sin(theta), 0],
        [np.sin(theta), np.cos(theta), 0],
        [0, 0, 1]
    ])
    return R @ p


def rotar(x: float, y: float, z: float, theta: float, axis: str) -> np.ndarray:
    """
    Rota un punto en 3D alrededor del eje especificado.

    Parameters:
        x (float): coordenada X del punto.
        y (float): coordenada Y del punto.
        z (float): coordenada Z del punto.
        theta (float): ángulo de rotación en radianes.
        axis (str): eje de rotación ('x', 'y' o 'z').

    Returns:
        np.ndarray: vector rotado como array de 3 elementos [x', y', z'].
    """
    if axis.lower() == 'x':
        return rot_x(x, y, z, theta)
    elif axis.lower() == 'y':
        return rot_y(x, y, z, theta)
    elif axis.lower() == 'z':
        return rot_z(x, y, z, theta)
    else:
        raise ValueError("El eje debe ser 'x', 'y' o 'z'.")


if __name__ == "__main__":
    x, y, z = 1, 0, 0
    theta = np.pi / 2  # 90 grados

    print("Rotación alrededor de X:", rot_x(x, y, z, theta))
    print("Rotación alrededor de Y:", rot_y(x, y, z, theta))
    print("Rotación alrededor de Z:", rot_z(x, y, z, theta))
    print("Rotación con wrapper en eje Z:", rotar(x, y, z, theta, 'z'))
