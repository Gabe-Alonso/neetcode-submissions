// Definition for a binary tree node.
// #[derive(Debug, PartialEq, Eq)]
// pub struct TreeNode {
//     pub val: i32,
//     pub left: Option<Rc<RefCell<TreeNode>>>,
//     pub right: Option<Rc<RefCell<TreeNode>>>,
// }
//
// impl TreeNode {
//     #[inline]
//     pub fn new(val: i32) -> Self {
//         TreeNode {
//             val,
//             left: None,
//             right: None,
//         }
//     }
// }

use std::cell::RefCell;
use std::rc::Rc;


impl Solution {
    pub fn build_tree(preorder: Vec<i32>, inorder: Vec<i32>) -> Option<Rc<RefCell<TreeNode>>> {
        Self::build(&preorder, &inorder)
    }

    fn build(preorder: &[i32], inorder: &[i32]) -> Option<Rc<RefCell<TreeNode>>> {
        if preorder.is_empty() {
            return None;
        }
        let pivot = preorder[0];
        let mut root = TreeNode::new(pivot);
        let p_ind = inorder.iter().position(|&x| x == pivot).unwrap();

        root.left = Self::build(&preorder[1..=p_ind], &inorder[..p_ind]);
        root.right = Self::build(&preorder[p_ind + 1..], &inorder[p_ind + 1..]);
        Some(Rc::new(RefCell::new(root)))
    }
}